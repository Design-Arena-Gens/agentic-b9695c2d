import { useState } from 'react'
import './App.css'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { FileText, Mail, MessageSquare, Loader2, Trash2 } from 'lucide-react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

interface Post {
  id: number
  topic: string
  tone: string
  length: string
  post_type: string
  content: string
  created_at: string
}

function App() {
  const [topic, setTopic] = useState('')
  const [tone, setTone] = useState('professional')
  const [length, setLength] = useState('medium')
  const [postType, setPostType] = useState('blog')
  const [loading, setLoading] = useState(false)
  const [generatedPost, setGeneratedPost] = useState<Post | null>(null)
  const [savedPosts, setSavedPosts] = useState<Post[]>([])

  const generatePost = async () => {
    if (!topic.trim()) {
      alert('Please enter a topic')
      return
    }

    setLoading(true)
    try {
      const response = await fetch(`${API_URL}/api/posts/generate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          topic,
          tone,
          length,
          post_type: postType,
        }),
      })

      if (!response.ok) {
        throw new Error('Failed to generate post')
      }

      const data = await response.json()
      setGeneratedPost(data)
      setSavedPosts([data, ...savedPosts])
    } catch (error) {
      console.error('Error generating post:', error)
      alert('Failed to generate post. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const deletePost = async (postId: number) => {
    try {
      await fetch(`${API_URL}/api/posts/${postId}`, {
        method: 'DELETE',
      })
      setSavedPosts(savedPosts.filter(post => post.id !== postId))
      if (generatedPost?.id === postId) {
        setGeneratedPost(null)
      }
    } catch (error) {
      console.error('Error deleting post:', error)
    }
  }

  const copyToClipboard = (text: string) => {
    navigator.clipboard.writeText(text)
    alert('Copied to clipboard!')
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-8">
            <h1 className="text-4xl font-bold text-gray-900 mb-2">Content Writing Agent</h1>
            <p className="text-lg text-gray-600">Generate professional content for blogs, social media, and emails</p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <Card>
              <CardHeader>
                <CardTitle>Generate New Content</CardTitle>
                <CardDescription>Configure your content preferences and generate</CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="space-y-2">
                  <Label htmlFor="topic">Topic</Label>
                  <Input
                    id="topic"
                    placeholder="Enter your topic (e.g., artificial intelligence)"
                    value={topic}
                    onChange={(e) => setTopic(e.target.value)}
                  />
                </div>

                <div className="space-y-2">
                  <Label htmlFor="postType">Content Type</Label>
                  <Select value={postType} onValueChange={setPostType}>
                    <SelectTrigger id="postType">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="blog">
                        <div className="flex items-center gap-2">
                          <FileText className="w-4 h-4" />
                          Blog Post
                        </div>
                      </SelectItem>
                      <SelectItem value="social">
                        <div className="flex items-center gap-2">
                          <MessageSquare className="w-4 h-4" />
                          Social Media
                        </div>
                      </SelectItem>
                      <SelectItem value="email">
                        <div className="flex items-center gap-2">
                          <Mail className="w-4 h-4" />
                          Email
                        </div>
                      </SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="tone">Tone</Label>
                  <Select value={tone} onValueChange={setTone}>
                    <SelectTrigger id="tone">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="professional">Professional</SelectItem>
                      <SelectItem value="casual">Casual</SelectItem>
                      <SelectItem value="persuasive">Persuasive</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="length">Length</Label>
                  <Select value={length} onValueChange={setLength}>
                    <SelectTrigger id="length">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="short">Short</SelectItem>
                      <SelectItem value="medium">Medium</SelectItem>
                      <SelectItem value="long">Long</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <Button 
                  onClick={generatePost} 
                  disabled={loading}
                  className="w-full"
                >
                  {loading ? (
                    <>
                      <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                      Generating...
                    </>
                  ) : (
                    'Generate Content'
                  )}
                </Button>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle>Generated Content</CardTitle>
                <CardDescription>Your AI-generated content will appear here</CardDescription>
              </CardHeader>
              <CardContent>
                {generatedPost ? (
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <div className="text-sm text-gray-500">
                        <span className="font-semibold">Topic:</span> {generatedPost.topic}
                      </div>
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={() => copyToClipboard(generatedPost.content)}
                      >
                        Copy
                      </Button>
                    </div>
                    <Textarea
                      value={generatedPost.content}
                      readOnly
                      className="min-h-96 font-mono text-sm"
                    />
                  </div>
                ) : (
                  <div className="flex items-center justify-center h-96 text-gray-400">
                    <div className="text-center">
                      <FileText className="w-16 h-16 mx-auto mb-4 opacity-50" />
                      <p>No content generated yet</p>
                      <p className="text-sm">Fill in the form and click Generate</p>
                    </div>
                  </div>
                )}
              </CardContent>
            </Card>
          </div>

          <Card className="mt-6">
            <CardHeader>
              <CardTitle>Saved Posts</CardTitle>
              <CardDescription>View and manage your generated content</CardDescription>
            </CardHeader>
            <CardContent>
              {savedPosts.length === 0 ? (
                <div className="text-center py-8 text-gray-400">
                  <p>No saved posts yet</p>
                </div>
              ) : (
                <Tabs defaultValue="0" className="w-full">
                  <TabsList className="w-full flex-wrap h-auto">
                    {savedPosts.map((post, index) => (
                      <TabsTrigger key={post.id} value={index.toString()} className="flex-1 min-w-32">
                        {post.topic.substring(0, 20)}...
                      </TabsTrigger>
                    ))}
                  </TabsList>
                  {savedPosts.map((post, index) => (
                    <TabsContent key={post.id} value={index.toString()} className="space-y-4">
                      <div className="flex items-center justify-between">
                        <div className="space-y-1">
                          <h3 className="font-semibold text-lg">{post.topic}</h3>
                          <div className="flex gap-4 text-sm text-gray-500">
                            <span>Type: {post.post_type}</span>
                            <span>Tone: {post.tone}</span>
                            <span>Length: {post.length}</span>
                          </div>
                        </div>
                        <div className="flex gap-2">
                          <Button
                            variant="outline"
                            size="sm"
                            onClick={() => copyToClipboard(post.content)}
                          >
                            Copy
                          </Button>
                          <Button
                            variant="destructive"
                            size="sm"
                            onClick={() => deletePost(post.id)}
                          >
                            <Trash2 className="w-4 h-4" />
                          </Button>
                        </div>
                      </div>
                      <Textarea
                        value={post.content}
                        readOnly
                        className="min-h-64 font-mono text-sm"
                      />
                    </TabsContent>
                  ))}
                </Tabs>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}

export default App
