import { Cog6ToothIcon, PlayIcon, SparklesIcon } from '@heroicons/react/24/outline'
import { Link } from 'react-router-dom'

import { Button } from '@/components/common/Button'
import { Card } from '@/components/common/Card'
import { SystemStatus } from '@/components/system/SystemStatus'
import { RecentVideos } from '@/components/video/RecentVideos'

export function Dashboard() {
  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
          AI Video Generation Workflow
        </h1>
        <p className="text-lg text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
          Create viral AI-generated videos featuring animated babies, animals, and characters. 
          Generate trending content with our self-hosted pipeline.
        </p>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="p-6">
          <div className="flex items-center space-x-4">
            <div className="flex-shrink-0">
              <PlayIcon className="h-8 w-8 text-blue-500" />
            </div>
            <div className="flex-1">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                Generate Video
              </h3>
              <p className="text-sm text-gray-500 dark:text-gray-400">
                Start creating your viral AI video
              </p>
            </div>
          </div>
          <div className="mt-4">
            <Link to="/generate">
              <Button className="w-full">
                Create New Video
              </Button>
            </Link>
          </div>
        </Card>

        <Card className="p-6">
          <div className="flex items-center space-x-4">
            <div className="flex-shrink-0">
              <SparklesIcon className="h-8 w-8 text-purple-500" />
            </div>
            <div className="flex-1">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                Templates
              </h3>
              <p className="text-sm text-gray-500 dark:text-gray-400">
                Browse trending templates
              </p>
            </div>
          </div>
          <div className="mt-4">
            <Button variant="outline" className="w-full">
              Browse Templates
            </Button>
          </div>
        </Card>

        <Card className="p-6">
          <div className="flex items-center space-x-4">
            <div className="flex-shrink-0">
              <Cog6ToothIcon className="h-8 w-8 text-gray-500" />
            </div>
            <div className="flex-1">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                Settings
              </h3>
              <p className="text-sm text-gray-500 dark:text-gray-400">
                Configure models and preferences
              </p>
            </div>
          </div>
          <div className="mt-4">
            <Link to="/settings">
              <Button variant="outline" className="w-full">
                Open Settings
              </Button>
            </Link>
          </div>
        </Card>
      </div>

      {/* Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Recent Videos */}
        <div className="lg:col-span-2">
          <Card>
            <div className="p-6 border-b border-gray-200 dark:border-gray-700">
              <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
                Recent Videos
              </h2>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                Your latest generated videos
              </p>
            </div>
            <RecentVideos />
          </Card>
        </div>

        {/* System Status */}
        <div className="lg:col-span-1">
          <Card>
            <div className="p-6 border-b border-gray-200 dark:border-gray-700">
              <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
                System Status
              </h2>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                Hardware and model status
              </p>
            </div>
            <SystemStatus />
          </Card>
        </div>
      </div>

      {/* Getting Started Section */}
      <Card className="p-8">
        <h2 className="text-2xl font-semibold text-gray-900 dark:text-white mb-4">
          Getting Started
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="text-center">
            <div className="w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center mx-auto mb-4">
              <span className="text-xl font-bold text-blue-600 dark:text-blue-400">1</span>
            </div>
            <h3 className="font-semibold text-gray-900 dark:text-white mb-2">
              Choose Your Character
            </h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">
              Select from baby humans, animals, celebrities, or cartoon characters
            </p>
          </div>
          <div className="text-center">
            <div className="w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center mx-auto mb-4">
              <span className="text-xl font-bold text-blue-600 dark:text-blue-400">2</span>
            </div>
            <h3 className="font-semibold text-gray-900 dark:text-white mb-2">
              Write Your Script
            </h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">
              Create a engaging prompt or use our trending templates
            </p>
          </div>
          <div className="text-center">
            <div className="w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center mx-auto mb-4">
              <span className="text-xl font-bold text-blue-600 dark:text-blue-400">3</span>
            </div>
            <h3 className="font-semibold text-gray-900 dark:text-white mb-2">
              Generate & Share
            </h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">
              Wait for AI magic and download your viral-ready video
            </p>
          </div>
        </div>
      </Card>
    </div>
  )
}