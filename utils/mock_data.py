"""Mock data generators for UI demonstration"""

def get_interview_questions(role):
    """Generate sample interview questions based on target role"""
    questions = {
        "Software Engineer - Frontend": [
            "Can you explain the virtual DOM and how React uses it for performance optimization?",
            "How would you handle state management in a large-scale React application?",
            "Describe your approach to making a web application accessible (WCAG compliance)."
        ],
        "Software Engineer - Backend": [
            "How do you design RESTful APIs? What are the best practices you follow?",
            "Explain database indexing and when you would use it.",
            "How would you handle authentication and authorization in a microservices architecture?"
        ],
        "Software Engineer - Full Stack": [
            "Walk me through how you would architect a real-time chat application.",
            "How do you ensure security across the full stack of your applications?",
            "Describe a challenging bug you encountered and how you debugged it."
        ],
        "Data Scientist": [
            "Explain the bias-variance tradeoff and how it affects model performance.",
            "How would you handle imbalanced datasets in a classification problem?",
            "Walk me through your process of feature engineering for a predictive model."
        ],
        "Product Manager": [
            "How do you prioritize features when you have limited resources?",
            "Describe a time when you had to make a decision with incomplete information.",
            "How do you measure the success of a product feature?"
        ],
        "UI/UX Designer": [
            "Walk me through your design process from research to final mockups.",
            "How do you handle conflicting feedback from stakeholders?",
            "Explain how you would conduct usability testing for a new feature."
        ]
    }
    
    return questions.get(role, [
        "Tell me about yourself and your background.",
        "What interests you about this role?",
        "Describe a challenging project you've worked on."
    ])

def get_mock_feedback():
    """Generate mock interview feedback"""
    return {
        "overall_score": 72,
        "duration": "5:42",
        "categories": {
            "Body Language": {
                "score": 68,
                "feedback": "Maintained good posture initially but showed signs of nervousness through fidgeting."
            },
            "Eye Contact": {
                "score": 65,
                "feedback": "Broke eye contact frequently, especially when discussing technical topics."
            },
            "Voice Tone": {
                "score": 75,
                "feedback": "Clear and confident tone, though pace varied significantly."
            },
            "Content Quality": {
                "score": 80,
                "feedback": "Strong technical knowledge with well-structured answers."
            },
            "Filler Words": {
                "score": 70,
                "feedback": "Used 'um' and 'like' 12 times during the interview."
            }
        },
        "timestamped_analysis": [
            {
                "timestamp": "0:15",
                "issue": "Broke eye contact while discussing your weakness",
                "severity": "medium",
                "prescription": "Practice the 'Triangle Gaze' method to maintain steady focus without staring."
            },
            {
                "timestamp": "1:23",
                "issue": "Slouched posture when explaining technical concepts",
                "severity": "medium",
                "prescription": "Record yourself and practice the 'Power Pose' before interviews to build muscle memory."
            },
            {
                "timestamp": "2:45",
                "issue": "Used 'um' 4 times in a single sentence",
                "severity": "low",
                "prescription": "Practice pausing instead of using filler words. Use the '3-second pause' technique."
            },
            {
                "timestamp": "3:30",
                "issue": "Speaking pace increased significantly when nervous",
                "severity": "medium",
                "prescription": "Practice breathing exercises. Take a deep breath before answering complex questions."
            },
            {
                "timestamp": "4:55",
                "issue": "Hands were clasped tightly, showing tension",
                "severity": "low",
                "prescription": "Use hand gestures naturally to emphasize points. Practice the 'Open Palm' technique."
            }
        ],
        "strengths": [
            "Strong technical knowledge and clear explanations",
            "Good use of examples from past projects",
            "Confident tone when discussing familiar topics",
            "Friendly and approachable demeanor"
        ],
        "key_improvements": [
            "Maintain consistent eye contact throughout responses",
            "Reduce filler words with strategic pauses",
            "Keep steady posture even during difficult questions",
            "Regulate speaking pace with breathing techniques"
        ]
    }

def get_drill_categories():
    """Get available practice drill categories"""
    return [
        {
            "name": "Eye Contact Mastery",
            "icon": "👁️",
            "description": "Learn to maintain confident eye contact without staring",
            "drills": [
                {
                    "title": "Triangle Gaze Technique",
                    "duration": "5 min",
                    "technique": "Look at left eye (3 sec) → right eye (3 sec) → bridge of nose (3 sec). Repeat.",
                    "benefit": "Creates natural eye contact pattern that feels engaged but not aggressive"
                },
                {
                    "title": "Eye Contact in Long Answers",
                    "duration": "10 min",
                    "technique": "Practice 30-second answers while maintaining 70-80% eye contact with camera.",
                    "benefit": "Builds stamina for maintaining eye contact during extended responses"
                }
            ]
        },
        {
            "name": "Confident Posture",
            "icon": "🧘",
            "description": "Master body language that conveys confidence and professionalism",
            "drills": [
                {
                    "title": "Power Pose Practice",
                    "duration": "2 min",
                    "technique": "Stand tall, shoulders back, feet shoulder-width apart for 2 minutes before interview.",
                    "benefit": "Increases testosterone by 20% and decreases cortisol by 25%, boosting confidence"
                },
                {
                    "title": "Posture Awareness",
                    "duration": "15 min",
                    "technique": "Record yourself answering questions. Review and note every posture shift.",
                    "benefit": "Develops awareness of nervous habits and slouching patterns"
                }
            ]
        },
        {
            "name": "Voice Modulation",
            "icon": "🎙️",
            "description": "Control your tone, pace, and volume for maximum impact",
            "drills": [
                {
                    "title": "Pace Control Exercise",
                    "duration": "10 min",
                    "technique": "Read a technical paragraph at 3 different speeds: slow, moderate, fast. Record and compare.",
                    "benefit": "Develops awareness of natural speaking pace and ability to regulate it"
                },
                {
                    "title": "Emphasis and Tone",
                    "duration": "8 min",
                    "technique": "Practice same sentence with emphasis on different words to change meaning.",
                    "benefit": "Learn to use vocal variety to make answers more engaging"
                }
            ]
        },
        {
            "name": "Filler Word Elimination",
            "icon": "🚫",
            "description": "Replace 'um', 'uh', 'like' with confident pauses",
            "drills": [
                {
                    "title": "3-Second Pause Technique",
                    "duration": "10 min",
                    "technique": "When you feel 'um' coming, pause for 3 seconds instead. Practice with timer.",
                    "benefit": "Trains brain to pause instead of filling silence with filler words"
                },
                {
                    "title": "Filler Word Awareness",
                    "duration": "15 min",
                    "technique": "Record 5-minute answer. Count filler words. Retry with goal of 50% reduction.",
                    "benefit": "Creates awareness of how often you use fillers and progress tracking"
                }
            ]
        },
        {
            "name": "Answer Structuring (STAR)",
            "icon": "⭐",
            "description": "Use the STAR method for clear, compelling answers",
            "drills": [
                {
                    "title": "STAR Framework Practice",
                    "duration": "20 min",
                    "technique": "Answer behavioral questions using: Situation → Task → Action → Result format.",
                    "benefit": "Creates organized, memorable answers that demonstrate impact"
                },
                {
                    "title": "30-Second STAR Summary",
                    "duration": "15 min",
                    "technique": "Condense a complex project into 30-second STAR format. Time yourself.",
                    "benefit": "Develops conciseness and ability to highlight key points quickly"
                }
            ]
        }
    ]

def get_job_roles():
    """Get list of available job roles for dropdown"""
    return [
        "Software Engineer - Frontend",
        "Software Engineer - Backend",
        "Software Engineer - Full Stack",
        "Software Engineer - DevOps",
        "Software Engineer - ML/AI",
        "Data Scientist",
        "Data Analyst",
        "Data Engineer",
        "Product Manager",
        "UI/UX Designer",
        "Product Designer",
        "Business Analyst",
        "Marketing Manager",
        "Sales Executive"
    ]
