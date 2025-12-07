# AI Chat Moderator

AI Chat Moderator is a prototype chat application for video games and online platforms that uses artificial intelligence to moderate image uploads in real time.

The system allows users to chat and upload photos, but **automatically blocks images** that:
- Contain nudity or explicit content
- Appear to include anyone under the age of 18

This project demonstrates how AI-powered computer vision can be integrated into a chat system to enforce safety rules before content is shared.

---

## Features

- ✅ Text chat interface (React)
- ✅ Image upload support
- ✅ AI-based nudity detection
- ✅ AI-based age estimation
- ✅ Automatic rejection of unsafe images
- ✅ Clear feedback to users when uploads are blocked
- ✅ Modular frontend / backend architecture

---

## Tech Stack

### Frontend
- React
- JavaScript
- HTML / CSS

### Backend
- Python
- Flask
- NudeNet (nudity detection)
- DeepFace (age estimation)
- TensorFlow
- OpenCV

---

## How It Works

1. The user types messages or uploads an image through the chat interface.
2. Images are sent to the Python backend via an API endpoint.
3. The backend runs:
   - **Nudity detection** to flag explicit content
   - **Age estimation** to block images of individuals who appear under 18
4. If the image passes all checks, it is allowed and shared in chat.
5. If the image fails any check, it is blocked and the user is notified with a reason.

> ⚠️ Age detection is an AI-based estimation and may not be exact. This project is intended for educational and prototype purposes.

---

## Project Structure

