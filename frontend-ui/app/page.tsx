"use client"
import { useState, useRef } from 'react';
import axios from 'axios'
const RAGChatInterface = () => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your AI assistant powered by RAG pipeline. Ask me anything about the documents you've ingested!",
      sender: 'ai',
      timestamp: new Date().toISOString()
    }
  ]);
  const [inputText, setInputText] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  // const [sources, setSources] = useState([]);
  const messagesEndRef = useRef(null);

  const handleSend = async () => {
    if (!inputText.trim()) return;

    const userMessage = {
      id: messages.length + 1,
      text: inputText,
      sender: 'user',
      timestamp: new Date().toISOString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputText('');
    setIsLoading(true);

    // Simulate API call to your FastAPI /ask endpoint
    try {
      // Replace with your actual API call
      const respose=await axios.post("http://localhost:8000/ask",{query:inputText})
      const response=respose.data;
      const aiMessage = {
        id: messages.length + 1,
        text: response.answer,
        sender: 'ai',
        timestamp: new Date().toISOString()
      };
      
      setMessages(prev => [...prev, aiMessage]);

      // const response = await fetch('/ask', {
      //   method: 'POST',
      //   headers: {
      //     'Content-Type': 'application/json',
      //   },
      //   body: JSON.stringify({ question: inputText })
      // });

      // const data = await response.json();
      
      // const aiMessage = {
      //   id: messages.length + 2,
      //   text: data.answer,
      //   sender: 'ai',
      //   timestamp: new Date().toISOString()
      // };

      // setMessages(prev => [...prev, aiMessage]);
      // setSources(data.sources || []);
    } catch (error) {
      // const errorMessage = {
      //   id: messages.length + 2,
      //   text: "Sorry, I encountered an error. Please try again.",
      //   sender: 'ai',
      //   timestamp: new Date().toISOString()
      // };
      console.log("Error",error)
      // setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  // const scrollToBottom = () => {
  //   messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  // };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className="bg-white/10 border-b border-white/20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">AI</span>
              </div>
              <div>
                <h1 className="text-xl font-bold text-white">RAG AI Assistant</h1>
                <p className="text-sm text-gray-300">Powered by Advanced Retrieval Pipeline</p>
              </div>
            </div>
            
            <div className="hidden sm:flex items-center space-x-4">
              <div className="flex items-center space-x-2 text-sm text-green-400">
                <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                <span>Pipeline Active</span>
              </div>
              <button className="bg-white/20 hover:bg-white/30 text-white px-4 py-2 rounded-lg transition-all duration-200">
                Settings
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          
          {/* Sidebar - Sources & Info */}
          <div className="lg:col-span-1 space-y-6">
            {/* Pipeline Status */}
            <div className="bg-white/10 rounded-2xl p-6 border border-white/20">
              <h3 className="text-lg font-semibold text-white mb-4">Pipeline Status</h3>
              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">URL Loader</span>
                  <span className="text-green-400">✓</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Ingestion</span>
                  <span className="text-green-400">✓</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Retrieval</span>
                  <span className="text-green-400">✓</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">LLM Ready</span>
                  <span className="text-green-400">✓</span>
                </div>
              </div>
            </div>

            {/* Sources Panel */}
            <div className="bg-white/10 rounded-2xl p-6 border border-white/20">
              <h3 className="text-lg font-semibold text-white mb-4">Retrieved Sources</h3>
              <div className="space-y-3 max-h-96 overflow-y-auto">
                {/* {sources.map((source, index) => (
                  <div key={index} className="bg-white/5 rounded-lg p-3 border border-white/10">
                    <div className="flex items-start space-x-2">
                      <div className="w-2 h-2 bg-blue-400 rounded-full mt-2 flex-shrink-0"></div>
                      <div className="flex-1 min-w-0">
                        <p className="text-sm text-white truncate">{source.title}</p>
                        <p className="text-xs text-gray-400 mt-1">{source.url}</p>
                        <div className="flex items-center space-x-2 mt-2">
                          <span className="text-xs bg-blue-500/20 text-blue-300 px-2 py-1 rounded">
                            Score: {source.score}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                ))} */}
                {/* {sources.length === 0 && (
                  <p className="text-gray-400 text-sm text-center py-4">
                    Sources will appear here when you ask a question
                  </p>
                )} */}
              </div>
            </div>
          </div>

          {/* Chat Area */}
          <div className="lg:col-span-3">
            <div className="bg-white/10  rounded-2xl border border-white/20 h-[600px] flex flex-col">
              
              {/* Messages Container */}
              <div className="flex-1 overflow-y-auto p-6 space-y-4">
                {messages.map((message) => (
                  <div
                    key={message.id}
                    className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    <div
                      className={`max-w-[80%] rounded-2xl p-4 ${
                        message.sender === 'user'
                          ? 'bg-gradient-to-r from-blue-500 to-purple-600 text-white'
                          : 'bg-white/20 text-white border border-white/30'
                      }`}
                    >
                      <div className="flex items-center space-x-2 mb-2">
                        <div className={`w-2 h-2 rounded-full ${
                          message.sender === 'user' ? 'bg-white' : 'bg-green-400'
                        }`}></div>
                        <span className="text-xs opacity-75">
                          {message.sender === 'user' ? 'You' : 'AI Assistant'}
                        </span>
                        <span className="text-xs opacity-50">
                          {new Date(message.timestamp).toLocaleTimeString()}
                        </span>
                      </div>
                      <p className="text-sm leading-relaxed">{message.text}</p>
                    </div>
                  </div>
                ))}
                
                {isLoading && (
                  <div className="flex justify-start">
                    <div className="max-w-[80%] rounded-2xl p-4 bg-white/20  text-white border border-white/30">
                      <div className="flex items-center space-x-2">
                        <div className="flex space-x-1">
                          <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce"></div>
                          <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                          <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                        </div>
                        <span className="text-sm">Thinking...</span>
                      </div>
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>

              {/* Input Area */}
              <div className="border-t border-white/20 p-6">
                <div className="flex space-x-4">
                  <div className="flex-1">
                    <input
                      type="text"
                      value={inputText}
                      onChange={(e) => setInputText(e.target.value)}
                      onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                      placeholder="Ask about your documents..."
                      className="w-full bg-white/10 border border-white/20 rounded-xl px-4 py-3 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                      disabled={isLoading}
                    />
                  </div>
                  <button
                    onClick={handleSend}
                    disabled={isLoading || !inputText.trim()}
                    className="bg-gradient-to-r from-blue-500 to-purple-600 text-white px-6 py-3 rounded-xl font-medium hover:from-blue-600 hover:to-purple-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-slate-900 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200"
                  >
                    Send
                  </button>
                </div>
                
                {/* Quick Actions */}
                <div className="flex flex-wrap gap-2 mt-4">
                  {[
                    "What documents are available?",
                    "Summarize the main topics",
                    "Explain the key concepts"
                  ].map((suggestion, index) => (
                    <button
                      key={index}
                      onClick={() => setInputText(suggestion)}
                      className="text-xs bg-white/5 hover:bg-white/10 text-gray-300 px-3 py-2 rounded-lg border border-white/10 transition-all duration-200 "
                    >
                      {suggestion}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            {/* Stats Bar */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mt-6">
              <div className="bg-white/10 rounded-xl p-4 border border-white/20 text-center">
                <div className="text-2xl font-bold text-white">{messages.length}</div>
                <div className="text-sm text-gray-300">Total Messages</div>
              </div>
              <div className="bg-white/10 rounded-xl p-4 border border-white/20 text-center">
                {/* <div className="text-2xl font-bold text-white">
                  {sources.reduce((acc, source) => acc + (source.score > 0.8 ? 1 : 0), 0)}
                </div> */}
                <div className="text-sm text-gray-300">High Confidence Sources</div>
              </div>
              <div className="bg-white/10 rounded-xl p-4 border border-white/20 text-center">
                <div className="text-2xl font-bold text-white">Active</div>
                <div className="text-sm text-gray-300">Pipeline Status</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RAGChatInterface;