from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
import logging
import whisper
import os
from docx import Document
from fpdf import FPDF
import io

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['DOWNLOAD_FOLDER'] = 'downloads'

# Ensure download directory exists
if not os.path.exists('downloads'):
    os.makedirs('downloads')

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/transcribe', methods=['POST'])
def transcribe():
    if 'file' not in request.files:
        return {'error': 'No file part'}
    file = request.files['file']
    if file.filename == '':
        return {'error': 'No selected file'}
    if file:
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            model = whisper.load_model("base")
            # Specify language for better accuracy with British English
            result = model.transcribe(filepath, language='en')
            transcription = result["text"]
            # Return both transcription and the original filename
            return jsonify({'transcription': transcription, 'filename': filename})
        except Exception as e:
            return {'error': str(e)}
        finally:
            # Clean up the uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)

@app.route('/prepare-download', methods=['POST'])
def prepare_download():
    logger.debug("Prepare download endpoint called")
    data = request.get_json()
    logger.debug(f"Received data: {data}")
    
    text = data.get('text', '')
    original_filename = data.get('filename', 'transcription')
    format_type = data.get('format', 'docx')
    base_filename, _ = os.path.splitext(original_filename)
    
    # Generate a unique filename to avoid collisions
    import uuid
    unique_id = str(uuid.uuid4())[:8]
    safe_filename = f"{base_filename}_{unique_id}"
    
    logger.debug(f"Creating {format_type} file for {safe_filename}")
    
    # Use the downloads directory
    downloads_dir = app.config['DOWNLOAD_FOLDER']
    file_extension = ''
    file_path = ''
    
    try:
        if format_type == 'docx':
            # Generate Word document
            try:
                file_extension = 'docx'
                file_path = os.path.join(downloads_dir, f"{safe_filename}.{file_extension}")
                
                document = Document()
                document.add_paragraph(text)
                document.save(file_path)
                
                logger.debug(f"DOCX document created successfully at {file_path}")
            except Exception as e:
                logger.error(f"Error creating DOCX: {str(e)}")
                return jsonify({"error": f"Failed to create DOCX: {str(e)}"}), 500
        
        elif format_type == 'pdf':
            # Generate PDF document
            try:
                file_extension = 'pdf'
                file_path = os.path.join(downloads_dir, f"{safe_filename}.{file_extension}")
                
                pdf = FPDF()
                pdf.add_page()
                pdf.set_font("Arial", size=12)
                # Split text into lines to avoid overflow
                lines = text.split('\n')
                for line in lines:
                    # Further split long lines
                    while len(line) > 0:
                        pdf.cell(0, 10, line[:80], ln=True)
                        line = line[80:]
                pdf.output(file_path)
                
                logger.debug(f"PDF document created successfully at {file_path}")
            except Exception as e:
                logger.error(f"Error creating PDF: {str(e)}")
                return jsonify({"error": f"Failed to create PDF: {str(e)}"}), 500
        
        else:
            # Default to plain text
            file_extension = 'txt'
            file_path = os.path.join(downloads_dir, f"{safe_filename}.{file_extension}")
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(text)
            
            logger.debug(f"Text file created successfully at {file_path}")
        
        # Return the download URL
        download_filename = f"{safe_filename}.{file_extension}"
        download_url = f"/download/{download_filename}"
        logger.debug(f"Created download URL: {download_url}")
        
        return jsonify({
            "success": True,
            "download_url": download_url,
            "filename": f"{base_filename}.{file_extension}"
        })
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500

@app.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    logger.debug(f"Download request for file: {filename}")
    
    try:
        # Serve the file from the downloads directory
        return send_from_directory(
            app.config['DOWNLOAD_FOLDER'],
            filename,
            as_attachment=True
        )
    except Exception as e:
        logger.error(f"Error serving download file: {str(e)}")
        return jsonify({"error": f"Failed to download file: {str(e)}"}), 404

if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=True)
