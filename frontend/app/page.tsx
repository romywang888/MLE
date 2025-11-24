'use client'

import { useState } from 'react'
import CourseList from '@/components/CourseList'
import Chatbot from '@/components/Chatbot'

export default function Home() {
  const [showChatbot, setShowChatbot] = useState(false)

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-blue-600 text-white shadow-lg">
        <div className="container mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold">🚗 Driver Training School</h1>
          <p className="mt-2 text-blue-100">
            Professional driving instruction with AI-powered support
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Hero Section */}
        <section className="mb-12 bg-white rounded-lg shadow-md p-8">
          <h2 className="text-2xl font-bold mb-4">
            Welcome to Our Driver Training School
          </h2>
          <p className="text-gray-700 mb-4">
            Learn to drive with confidence from certified instructors. We offer
            comprehensive courses for beginners and advanced drivers.
          </p>
          <div className="grid md:grid-cols-3 gap-4 mt-6">
            <div className="bg-blue-50 p-4 rounded-lg">
              <h3 className="font-bold text-lg mb-2">✓ Certified Instructors</h3>
              <p className="text-sm text-gray-600">
                10+ years of experience
              </p>
            </div>
            <div className="bg-blue-50 p-4 rounded-lg">
              <h3 className="font-bold text-lg mb-2">✓ Modern Vehicles</h3>
              <p className="text-sm text-gray-600">
                Dual-control cars for safety
              </p>
            </div>
            <div className="bg-blue-50 p-4 rounded-lg">
              <h3 className="font-bold text-lg mb-2">✓ 95% Pass Rate</h3>
              <p className="text-sm text-gray-600">
                First-time test success
              </p>
            </div>
          </div>
        </section>

        {/* Courses Section */}
        <CourseList />

        {/* Contact Section */}
        <section className="mt-12 bg-white rounded-lg shadow-md p-8">
          <h2 className="text-2xl font-bold mb-4">Contact Us</h2>
          <div className="grid md:grid-cols-2 gap-6">
            <div>
              <h3 className="font-semibold mb-2">📞 Phone</h3>
              <p className="text-gray-700">(555) 123-4567</p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">📧 Email</h3>
              <p className="text-gray-700">info@driverschool.com</p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">📍 Address</h3>
              <p className="text-gray-700">123 Main Street, City, State 12345</p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">🕐 Hours</h3>
              <p className="text-gray-700">Mon-Sat: 8 AM - 6 PM</p>
            </div>
          </div>
        </section>
      </main>

      {/* Chatbot Button */}
      <button
        onClick={() => setShowChatbot(!showChatbot)}
        className="fixed bottom-6 right-6 bg-blue-600 text-white rounded-full p-4 shadow-lg hover:bg-blue-700 transition-colors z-50"
        aria-label="Toggle chatbot"
      >
        {showChatbot ? (
          <svg
            xmlns="http://www.w3.org/2000/svg"
            className="h-6 w-6"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        ) : (
          <svg
            xmlns="http://www.w3.org/2000/svg"
            className="h-6 w-6"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"
            />
          </svg>
        )}
      </button>

      {/* Chatbot Component */}
      {showChatbot && <Chatbot onClose={() => setShowChatbot(false)} />}

      {/* Footer */}
      <footer className="bg-gray-800 text-white mt-12">
        <div className="container mx-auto px-4 py-6 text-center">
          <p>&copy; 2024 Driver Training School. All rights reserved.</p>
        </div>
      </footer>
    </div>
  )
}
