# FastAPI WebSocket Chat

A minimal real-time chat application built with FastAPI using WebSockets for instant messaging between multiple users.

## 🚀 Overview

This project demonstrates a simple yet powerful multi-user chat system leveraging FastAPI's WebSocket support. Users can connect with unique usernames and communicate in real-time through both public broadcasts and private messages.

## ✨ Features

- **Multi-user Support**: Connect multiple users simultaneously with unique usernames
- **Real-time Communication**: Bi-directional WebSocket communication for instant messaging
- **User Notifications**: Automatic notifications when users join or leave the chat
- **Private Messaging**: Send private messages using `@username:message` syntax
- **Clean UI**: Simple and intuitive web interface built with Jinja2 templates

## 🛠️ Technologies Used

- **Python 3.11+** - Core programming language
- **FastAPI** - Modern, fast web framework for building APIs
- **WebSockets** - Real-time communication protocol
- **Jinja2** - Template engine for frontend rendering
- **Uvicorn** - ASGI server for running the application

## 📋 Prerequisites

Before running this application, ensure you have:

- Python 3.11 or later installed
- pip package manager
- A modern web browser with WebSocket support

## 🔧 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/MuradGsm/fastapi_wesockets_rchats.git
   cd fastapi_wesockets_rchats
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn jinja2
   ```

## 🚀 Running the Application

1. **Start the server using Uvicorn:**
   ```bash
   uvicorn main:app --reload
   ```

2. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:8000
   ```

3. **Start chatting:**
   - Choose a unique username
   - Send public messages to all users
   - Send private messages using `@username:your message`

## 📱 Usage Examples

### Public Message
```
Hello everyone!
```

### Private Message
```
@john:Hey John, how are you doing?
```

## 🏗️ Project Structure

```
fastapi_wesockets_rchats/
├── main.py              # Main FastAPI application
├── templates/           # Jinja2 HTML templates
│   └── İndex.html       # Chat interface
├── static/             # Static files (CSS, JS)
└── README.md           # Project documentation
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🐛 Issues

If you encounter any problems or have suggestions, please [open an issue](https://github.com/MuradGsm/fastapi_wesockets_rchats/issues) on GitHub.

## 🙏 Acknowledgments

- FastAPI team for the excellent framework
- The Python community for continuous support and inspiration

---

**Made with ❤️ using FastAPI and WebSockets**