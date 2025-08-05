# Deploying Your Transcription App on Render.com

This guide provides step-by-step instructions for deploying your Flask-based transcription application on Render.com.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Preparing Your Application](#preparing-your-application)
3. [Creating a Render Account](#creating-a-render-account)
4. [Deploying Your Web Service](#deploying-your-web-service)
5. [Environment Variables](#environment-variables)
6. [Monitoring and Logs](#monitoring-and-logs)
7. [Troubleshooting](#troubleshooting)
8. [Additional Resources](#additional-resources)

## Prerequisites

Before deploying to Render.com, ensure you have:

- A GitHub, GitLab, or Bitbucket account with your project repository
- Your application code is ready for production
- All dependencies listed in `requirements.txt`
- A `runtime.txt` file (if you need a specific Python version)

## Preparing Your Application

### 1. Update Your Flask Application

Modify your `app.py` to use the PORT environment variable provided by Render:

```python
if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
```

### 2. Create a Procfile

Create a file named `Procfile` (no extension) in your project root:

```
web: gunicorn app:app
```

### 3. Update requirements.txt

Ensure your `requirements.txt` includes gunicorn:

```
Flask
openai-whisper
fpdf2
python-docx
gunicorn
```

### 4. Create a runtime.txt (Optional)

If you need a specific Python version:

```
python-3.9.18
```

## Creating a Render Account

1. Go to [Render.com](https://render.com/) and sign up for an account
2. Verify your email address
3. Connect your GitHub/GitLab/Bitbucket account

## Deploying Your Web Service

1. From the Render dashboard, click **New** and select **Web Service**
2. Connect your repository
3. Configure your web service:
   - **Name**: Choose a name for your service (e.g., `transcription-app`)
   - **Environment**: Select `Python`
   - **Region**: Choose the region closest to your users
   - **Branch**: Select your main branch (e.g., `main` or `master`)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Select the appropriate plan (Free tier is available for testing)

4. Click **Create Web Service**

## Environment Variables

Set up environment variables in the Render dashboard:

1. Navigate to your web service
2. Go to the **Environment** tab
3. Add the following variables if needed:
   - `FLASK_ENV`: `production`
   - `FLASK_APP`: `app.py`
   - Any API keys or secrets your application requires

## File Storage Considerations

Render's free and standard plans use ephemeral storage, which means files written to the filesystem may not persist between deploys or service restarts. For your transcription app, consider:

1. **Temporary Files**: Files in `uploads` and `downloads` folders will be lost on redeploys
2. **Solutions**:
   - Use Render Disk for persistent storage (paid feature)
   - Use cloud storage services like AWS S3, Google Cloud Storage, or similar
   - Implement in-memory processing where possible

### Implementing Cloud Storage (Recommended)

For production use, modify your app to use cloud storage instead of local filesystem:

1. Add the appropriate SDK to your requirements.txt (e.g., `boto3` for AWS S3)
2. Update your file handling code to use cloud storage
3. Set the necessary environment variables in Render dashboard

## Monitoring and Logs

1. Access logs from your Render dashboard
2. Go to your web service and click on the **Logs** tab
3. View real-time logs or search through historical logs

## Troubleshooting

### Common Issues

1. **Build Failures**:
   - Check your `requirements.txt` for compatibility issues
   - Ensure all dependencies can be installed in the Render environment

2. **Application Errors**:
   - Check logs for runtime errors
   - Verify environment variables are correctly set

3. **Performance Issues**:
   - Consider upgrading your plan for more resources
   - Optimize your application code

### Whisper Model Considerations

The Whisper model can be resource-intensive. For production:

1. Consider using a higher-tier Render plan with more RAM
2. Optimize model loading by using a smaller model variant if possible
3. Implement request queuing for handling multiple transcription requests

## Additional Resources

- [Render Python Documentation](https://render.com/docs/deploy-python)
- [Flask Deployment Best Practices](https://flask.palletsprojects.com/en/2.0.x/deploying/)
- [Render Disk for Persistent Storage](https://render.com/docs/disks)
- [Render Environment Variables](https://render.com/docs/environment-variables)

## Support

If you encounter issues with your Render deployment, you can:

1. Check the [Render Status Page](https://status.render.com/)
2. Visit the [Render Help Center](https://render.com/docs)
3. Contact Render support through your dashboard
