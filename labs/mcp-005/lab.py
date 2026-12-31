"""Local read-only business contract, not an MCP server."""
COURSES = {"A": {"id":"A", "title":"Agent basics", "version":1}}
def get_course(principal, course_id):
    if principal != "reader":
        return {"error":"denied"}
    if not isinstance(course_id, str) or not course_id.strip() or len(course_id) > 32:
        return {"error":"invalid_id"}
    if course_id not in COURSES:
        return {"error":"not_found"}
    return {"course":dict(COURSES[course_id])}
if __name__ == "__main__":
    for user, value in [("reader","A"),("reader",""),("reader","B"),("reader",1),("guest","A")]:
        print(get_course(user,value))
