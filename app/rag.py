from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
import uuid

client = QdrantClient(host="localhost", port=6333)
model = SentenceTransformer("all-MiniLM-L6-v2")
COLLECTION = "placement_data"

def init_collection():
    existing = [c.name for c in client.get_collections().collections]
    if COLLECTION not in existing:
        client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE)
        )

def seed_data():
    init_collection()
    count = client.count(collection_name=COLLECTION).count
    if count > 0:
        return  # already seeded

    documents = [
        {"company": "Google", "content": "Google interviews have 4-5 rounds. Coding rounds focus heavily on DSA - arrays, graphs, DP. System design is mandatory for SDE2+. Difficulty is Hard. Salary range 30-45 LPA for freshers in India."},
        {"company": "Google", "content": "Google on-campus hiring at IITs and NITs. Off-campus through referrals and LinkedIn. CGPA cutoff usually 7.5+. Online assessment on HackerRank with 3 DSA problems in 90 minutes."},
        {"company": "Amazon", "content": "Amazon has 4 rounds - OA, 2 technical, 1 HR. Leadership principles are heavily tested in behavioral rounds. DSA focus on trees, graphs, DP. Salary 25-40 LPA for freshers."},
        {"company": "Amazon", "content": "Amazon SDE1 hiring active on-campus and off-campus. OA has 2 coding questions + work style survey. Technical rounds on Chime with shared editor. 14 leadership principles must be prepared."},
        {"company": "Microsoft", "content": "Microsoft has 4-5 rounds. Focus on problem solving, OOP, and system design. DSA topics include arrays, linked lists, trees, graphs. Salary 25-45 LPA for freshers in India."},
        {"company": "Microsoft", "content": "Microsoft hiring through MSIDC Hyderabad and Bangalore. On-campus at top NITs and IITs. Interviews focus on clean code and optimization. Behavioral questions around growth mindset."},
        {"company": "Flipkart", "content": "Flipkart has 3-4 rounds. Machine coding round is unique - build a working system in 90 min. DSA focus on trees, graphs. Salary 20-35 LPA for freshers."},
        {"company": "Flipkart", "content": "Flipkart SDE hiring active. Machine coding round tests real-world design skills. OA on HackerEarth. Strong emphasis on data structures and low level design."},
        {"company": "TCS", "content": "TCS NQT has 3 sections - verbal, reasoning, coding. Difficulty is Easy-Medium. Mass recruiter, high selection rate. Salary 3.5-7 LPA for freshers. Digital profile gets 7 LPA."},
        {"company": "Infosys", "content": "Infosys InfyTQ platform for hiring. Specialist programmer track pays 9 LPA. System Engineer pays 3.6 LPA. Easy DSA questions. Focus on basics and aptitude."},
        {"company": "Wipro", "content": "Wipro NLTH hiring process. 3 rounds - online test, technical, HR. Easy difficulty. Salary 3.5 LPA base. WILP program for working professionals."},
        {"company": "Atlassian", "content": "Atlassian has 4 rounds. Values fit is very important. DSA medium difficulty. System design for senior roles. Salary 30-50 LPA. Remote-first culture questions asked."},
        {"company": "Adobe", "content": "Adobe has 4-5 rounds. Focus on DSA and system design. Creative problem solving valued. Salary 25-40 LPA for freshers. On-campus at top IITs."},
        {"company": "Salesforce", "content": "Salesforce has 3-4 rounds. Focus on DSA, system design, and Salesforce platform knowledge. Salary 25-40 LPA. Ohana culture fit questions in HR round."},
    ]

    points = []
    for doc in documents:
        vector = model.encode(doc["content"]).tolist()
        points.append(PointStruct(
            id=str(uuid.uuid4()),
            vector=vector,
            payload=doc
        ))

    client.upsert(collection_name=COLLECTION, points=points)
    print(f"Seeded {len(points)} documents into Qdrant")

def retrieve(company: str, top_k: int = 3) -> list[str]:
    query = f"{company} interview experience hiring process salary DSA"
    vector = model.encode(query).tolist()
    
    from qdrant_client.models import Filter, FieldCondition, MatchValue
    
    results = client.query_points(
        collection_name=COLLECTION,
        query=vector,
        limit=top_k,
        query_filter=Filter(
            must=[FieldCondition(key="company", match=MatchValue(value=company.title()))]
        )
    ).points
    
    if not results:
        results = client.query_points(
            collection_name=COLLECTION,
            query=vector,
            limit=top_k
        ).points
    
    return [r.payload["content"] for r in results]
