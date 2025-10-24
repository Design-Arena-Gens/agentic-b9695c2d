from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import random
from datetime import datetime

app = FastAPI()

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

posts_db = []

class PostRequest(BaseModel):
    topic: str
    tone: Optional[str] = "professional"
    length: Optional[str] = "medium"
    post_type: Optional[str] = "blog"

class Post(BaseModel):
    id: int
    topic: str
    tone: str
    length: str
    post_type: str
    content: str
    created_at: str

BLOG_TEMPLATES = {
    "professional": [
        "In today's rapidly evolving landscape, {topic} has emerged as a critical consideration for businesses and individuals alike. Understanding the nuances of this subject can provide significant advantages in both strategic planning and day-to-day operations.\n\nThe importance of {topic} cannot be overstated. As we navigate through complex challenges, having a solid grasp of these concepts enables better decision-making and more effective outcomes. Industry leaders have consistently emphasized the value of staying informed and adapting to new developments in this area.\n\nKey considerations include thorough research, strategic implementation, and continuous evaluation of results. By taking a methodical approach, organizations can maximize their potential and achieve sustainable growth. The future of {topic} looks promising, with innovative solutions and best practices continuing to emerge.\n\nIn conclusion, investing time and resources into understanding {topic} is not just beneficial—it's essential for long-term success in today's competitive environment.",
        "The landscape of {topic} continues to evolve at an unprecedented pace. As professionals in this field, we must stay ahead of emerging trends and adapt our strategies accordingly. This comprehensive analysis explores the key aspects that define success in this domain.\n\nRecent developments have shown that a strategic approach to {topic} yields measurable results. Organizations that prioritize this area consistently outperform their competitors and establish themselves as industry leaders. The data speaks for itself, demonstrating clear correlations between focused efforts and positive outcomes.\n\nImplementing best practices requires careful planning and execution. From initial assessment to final deployment, each phase demands attention to detail and commitment to excellence. Stakeholders across all levels must align their objectives to ensure cohesive progress.\n\nLooking forward, the trajectory of {topic} suggests continued growth and innovation. By maintaining our focus on quality and staying informed about industry developments, we position ourselves for sustained success in an ever-changing marketplace."
    ],
    "casual": [
        "Hey there! Let's talk about {topic} for a minute. You know what? This is actually way more interesting than it sounds at first.\n\nSo here's the thing - {topic} affects pretty much everyone these days, whether you realize it or not. I've been diving into this lately, and honestly, it's kind of fascinating once you get past all the jargon and complicated stuff.\n\nWhat really caught my attention is how practical this all is. Like, you can actually use this information in your everyday life. It's not just theoretical mumbo-jumbo - it's real, actionable stuff that makes a difference.\n\nThe cool part? You don't need to be an expert to get started. Just take it one step at a time, stay curious, and don't be afraid to experiment a little. Trust me, once you start seeing the results, you'll wonder why you didn't look into this sooner.\n\nBottom line: {topic} is definitely worth your time. Give it a shot and see what happens!",
        "Alright, let's dive into {topic} - and I promise to keep this fun and easy to follow!\n\nFirst off, if you've been hearing about {topic} everywhere and wondering what the fuss is about, you're not alone. It seems like everyone's talking about it these days, and for good reason. This stuff actually matters, and it's not as complicated as some people make it sound.\n\nHere's what I've learned: the key is to start simple and build from there. Don't get overwhelmed by all the information out there. Just focus on the basics first, and everything else will start to make sense.\n\nOne thing that really helped me was just jumping in and trying things out. Sure, you might make a few mistakes along the way, but that's totally normal and actually part of the learning process. The important thing is to keep going and not give up.\n\nSo yeah, {topic} is pretty awesome once you get into it. Give yourself permission to be a beginner, have some fun with it, and enjoy the journey!"
    ],
    "persuasive": [
        "The time to act on {topic} is now. Every day that passes without addressing this critical issue represents a missed opportunity for growth, improvement, and success.\n\nConsider the facts: organizations and individuals who have embraced {topic} are already seeing remarkable results. They're not just keeping pace with change—they're leading it. Meanwhile, those who hesitate risk falling behind in an increasingly competitive landscape.\n\nThe evidence is overwhelming. Study after study confirms that prioritizing {topic} leads to measurable improvements across multiple metrics. From increased efficiency to enhanced outcomes, the benefits are clear and substantial. Can you really afford to ignore these proven advantages?\n\nBut here's the real question: What's holding you back? Fear of change? Uncertainty about where to start? These concerns are natural, but they shouldn't prevent you from taking action. The resources and support you need are readily available.\n\nDon't let this opportunity pass you by. The leaders of tomorrow are the ones who take decisive action today. Join them. Embrace {topic} and position yourself for the success you deserve. The choice is yours—make it count.",
        "Imagine a future where {topic} is no longer a challenge but an advantage. That future is within your reach, but only if you're willing to take the first step today.\n\nLet's be honest: the status quo isn't working. You know it, I know it, and the data confirms it. Continuing down the same path will only lead to the same results—or worse. But there's a better way forward, and it starts with {topic}.\n\nThink about the most successful people and organizations in your field. What do they have in common? They recognized the importance of {topic} early on and made it a priority. They didn't wait for perfect conditions or complete certainty. They took action, and now they're reaping the rewards.\n\nYou have the same opportunity right now. The tools, knowledge, and resources are all available. What's missing is simply the decision to commit. And make no mistake—this is a decision that will define your trajectory for years to come.\n\nSo here's my challenge to you: Stop waiting. Stop hesitating. Take control of your future by embracing {topic} today. Your future self will thank you for the courage you show right now."
    ]
}

SOCIAL_TEMPLATES = {
    "professional": [
        "Excited to share insights on {topic}! 🚀\n\nIn today's dynamic environment, understanding {topic} is more crucial than ever. Key takeaways:\n\n✓ Strategic approach drives results\n✓ Continuous learning is essential\n✓ Innovation leads to competitive advantage\n\nWhat's your experience with {topic}? Let's discuss in the comments!\n\n#Professional #Industry #Growth",
        "Quick thoughts on {topic} 💡\n\nThe landscape is evolving rapidly, and staying informed is key to success. Here's what matters:\n\n→ Data-driven decisions\n→ Stakeholder alignment\n→ Long-term vision\n\nHow are you approaching {topic} in your organization? Would love to hear your perspective.\n\n#Business #Strategy #Leadership"
    ],
    "casual": [
        "Just had a lightbulb moment about {topic}! 💭\n\nYou know when something just clicks? Yeah, that just happened. Been exploring this lately and wow - it's way cooler than I expected!\n\nAnyone else geeking out over {topic} right now? Drop a comment, let's chat! 👇\n\n#Learning #Curious #NewDiscoveries",
        "Real talk about {topic} 🗣️\n\nOkay so I've been diving into this and here's the thing - it's actually pretty awesome once you get past the intimidating parts.\n\nWho else is on this journey? Let's connect!\n\n#Community #Growth #RealTalk"
    ],
    "persuasive": [
        "Stop scrolling. This is important. ⚠️\n\n{topic} isn't just another trend - it's a game-changer. And if you're not paying attention, you're already behind.\n\nThe leaders in our industry aren't waiting. They're taking action NOW. The question is: will you join them?\n\nDon't let this opportunity pass you by. The time to act is today.\n\n#TakeAction #Leadership #Success",
        "Here's what nobody tells you about {topic}: 🔥\n\nIt's not optional anymore. It's essential.\n\nThe organizations winning right now? They made {topic} a priority months ago. They didn't wait for perfect conditions. They just started.\n\nYour move. What are you waiting for?\n\n#Motivation #Action #Results"
    ]
}

EMAIL_TEMPLATES = {
    "professional": [
        "Subject: Important Update Regarding {topic}\n\nDear Team,\n\nI hope this message finds you well. I'm writing to share some important information regarding {topic} that I believe will be valuable for our ongoing initiatives.\n\nAs we continue to navigate the evolving landscape of our industry, it has become increasingly clear that {topic} represents a significant opportunity for our organization. Recent developments have highlighted the importance of staying informed and proactive in this area.\n\nI would like to propose that we schedule a meeting to discuss how we can best leverage these insights for our strategic objectives. Your input and expertise will be invaluable as we chart our course forward.\n\nPlease let me know your availability for a discussion in the coming week. I'm confident that by working together, we can develop an effective approach that aligns with our organizational goals.\n\nThank you for your continued dedication and collaboration.\n\nBest regards",
        "Subject: Strategic Insights on {topic}\n\nDear Colleagues,\n\nI wanted to reach out regarding {topic}, as I believe this presents an important opportunity for our team to consider.\n\nOur analysis indicates that organizations prioritizing this area are seeing measurable improvements in their operations and outcomes. Given our current objectives, I believe we should explore how these principles might apply to our work.\n\nKey considerations include:\n- Strategic alignment with our goals\n- Resource allocation and timeline\n- Potential impact on our stakeholders\n\nI would appreciate the opportunity to discuss this further at your earliest convenience. Please feel free to share any initial thoughts or questions you may have.\n\nLooking forward to our conversation.\n\nWarm regards"
    ],
    "casual": [
        "Subject: Quick thought about {topic}\n\nHey!\n\nHope you're having a great day! I wanted to shoot you a quick message about {topic} - something I've been thinking about lately.\n\nSo here's the thing: I came across some really interesting stuff about this, and I immediately thought of you. I think it could be super relevant to what we've been working on.\n\nNo pressure or anything, but I'd love to grab a coffee (virtual or real!) and chat about it sometime. I think you'd find it pretty interesting, and I'd definitely value your take on it.\n\nLet me know if you're up for it!\n\nCheers",
        "Subject: You'll want to hear about this - {topic}\n\nHi there!\n\nQuick note because I know you're busy - but I had to share this with you.\n\nI've been exploring {topic} recently and honestly, it's been kind of eye-opening. The more I learn, the more I think this could be really useful for what we're doing.\n\nWant to catch up soon and talk it through? I promise to keep it brief and interesting!\n\nTalk soon!"
    ],
    "persuasive": [
        "Subject: Time-Sensitive Opportunity: {topic}\n\nDear Decision Maker,\n\nI'm reaching out because I believe you need to know about a critical opportunity related to {topic}.\n\nThe facts are clear: organizations that have already taken action in this area are seeing significant advantages over their competitors. Every day that passes without addressing this represents a missed opportunity for growth and improvement.\n\nHere's what you need to know:\n\n1. The window for early adoption is closing\n2. The ROI for those who act now is substantial\n3. The cost of inaction continues to increase\n\nI strongly encourage you to prioritize this discussion. The leaders who will define the future of our industry are taking action today—not tomorrow.\n\nI'm available to discuss this further at your earliest convenience. This is not something that should be delayed.\n\nI look forward to your response.\n\nRespectfully",
        "Subject: Don't Miss This - {topic}\n\nAttention:\n\nThis message concerns a critical matter that demands your immediate attention: {topic}.\n\nLet me be direct: your competitors are already moving on this. While you're reading this email, they're implementing strategies that will give them a significant advantage in the marketplace.\n\nThe question isn't whether {topic} matters—the data has already settled that debate. The question is whether you'll be among the leaders or the followers.\n\nI urge you to take action now. Schedule a meeting. Allocate resources. Make this a priority. The cost of hesitation is simply too high.\n\nYour next move will determine your position in the market for years to come. Choose wisely.\n\nReady to discuss? Let's talk immediately.\n\nUrgently"
    ]
}

def generate_content(topic: str, tone: str, length: str, post_type: str) -> str:
    templates = {
        "blog": BLOG_TEMPLATES,
        "social": SOCIAL_TEMPLATES,
        "email": EMAIL_TEMPLATES
    }
    
    selected_templates = templates.get(post_type, BLOG_TEMPLATES)
    tone_templates = selected_templates.get(tone, selected_templates.get("professional", []))
    
    if not tone_templates:
        tone_templates = BLOG_TEMPLATES["professional"]
    
    template = random.choice(tone_templates)
    content = template.format(topic=topic)
    
    if length == "short" and len(content) > 500:
        sentences = content.split(". ")
        content = ". ".join(sentences[:3]) + "."
    elif length == "long" and len(content) < 1000:
        content = content + "\n\n" + content
    
    return content

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.post("/api/posts/generate", response_model=Post)
async def generate_post(request: PostRequest):
    try:
        content = generate_content(
            request.topic,
            request.tone,
            request.length,
            request.post_type
        )
        
        post = Post(
            id=len(posts_db) + 1,
            topic=request.topic,
            tone=request.tone,
            length=request.length,
            post_type=request.post_type,
            content=content,
            created_at=datetime.now().isoformat()
        )
        
        posts_db.append(post)
        return post
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/posts", response_model=List[Post])
async def get_posts():
    return posts_db

@app.get("/api/posts/{post_id}", response_model=Post)
async def get_post(post_id: int):
    for post in posts_db:
        if post.id == post_id:
            return post
    raise HTTPException(status_code=404, detail="Post not found")

@app.delete("/api/posts/{post_id}")
async def delete_post(post_id: int):
    global posts_db
    posts_db = [post for post in posts_db if post.id != post_id]
    return {"message": "Post deleted successfully"}
