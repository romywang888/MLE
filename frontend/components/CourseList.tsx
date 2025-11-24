'use client'

import { useState, useEffect } from 'react'
import axios from 'axios'

const API_URL = process.env.API_GATEWAY_URL || 'http://localhost:8000'

interface Course {
  id: string
  name: string
  description: string
  course_type: string
  level: string
  duration_hours: number
  price: number
  max_students: number
}

export default function CourseList() {
  const [courses, setCourses] = useState<Course[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetchCourses()
  }, [])

  const fetchCourses = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/courses/courses`)
      setCourses(response.data)
      setLoading(false)
    } catch (err) {
      setError('Failed to load courses. Please try again later.')
      setLoading(false)
      // Add some sample courses for demo purposes
      setCourses([
        {
          id: '1',
          name: 'Beginner Driving Course',
          description: 'Perfect for new drivers. Learn the basics of driving with our certified instructors.',
          course_type: 'practical',
          level: 'beginner',
          duration_hours: 20,
          price: 500,
          max_students: 10,
        },
        {
          id: '2',
          name: 'Defensive Driving',
          description: 'Advanced techniques for safe and defensive driving.',
          course_type: 'defensive',
          level: 'intermediate',
          duration_hours: 10,
          price: 300,
          max_students: 10,
        },
        {
          id: '3',
          name: 'Highway Driving',
          description: 'Build confidence driving on highways and freeways.',
          course_type: 'practical',
          level: 'intermediate',
          duration_hours: 8,
          price: 200,
          max_students: 10,
        },
      ])
    }
  }

  if (loading) {
    return (
      <section className="mb-12">
        <h2 className="text-2xl font-bold mb-6">Our Courses</h2>
        <div className="text-center py-8">Loading courses...</div>
      </section>
    )
  }

  return (
    <section className="mb-12">
      <h2 className="text-2xl font-bold mb-6">Our Courses</h2>
      {error && (
        <div className="bg-yellow-50 border border-yellow-200 text-yellow-800 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}
      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {courses.map((course) => (
          <div
            key={course.id}
            className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow"
          >
            <div className="flex justify-between items-start mb-3">
              <h3 className="text-xl font-bold text-gray-800">{course.name}</h3>
              <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded">
                {course.level}
              </span>
            </div>
            <p className="text-gray-600 mb-4 text-sm">{course.description}</p>
            <div className="space-y-2 mb-4">
              <div className="flex justify-between text-sm">
                <span className="text-gray-500">Duration:</span>
                <span className="font-semibold">{course.duration_hours} hours</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-500">Class Size:</span>
                <span className="font-semibold">Max {course.max_students} students</span>
              </div>
              <div className="flex justify-between items-center pt-2 border-t">
                <span className="text-2xl font-bold text-blue-600">
                  ${course.price}
                </span>
              </div>
            </div>
            <button className="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700 transition-colors">
              Book Now
            </button>
          </div>
        ))}
      </div>
    </section>
  )
}
