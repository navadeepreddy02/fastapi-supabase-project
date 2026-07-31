from fastapi import FastAPI
from db_c import supabase_obj

fast_api_obj = FastAPI()

@fast_api_obj.get("/get_all_r_jobs")
def get_all_r_jobs():
    all_r_jobs=supabase_obj.table("jobs").select("*").execute()
    return all_r_jobs

@fast_api_obj.get("/get_jobs")
def get_jobs(payload:dict):
    all_jobs=supabase_obj.table("jobs").select("*").eq("recruiter_id",payload["recruiter_id"]).execute()
    return all_jobs

@fast_api_obj.post("/post_job")
def post_job(payload:dict):
    res=supabase_obj.table("jobs").insert(payload).execute()
    return res

@fast_api_obj.post("/login")
def login(payload:dict):
    email = payload["email"]
    password = payload["password"]

    auth_login_user=supabase_obj.auth.sign_in_with_password({
        "email":email,
        "password":password
        
    })

    login_user_id=auth_login_user.user.id
    profile=supabase_obj.table("profiles2").select("*").eq("id",login_user_id).execute()

    
    return{
        "access_token":auth_login_user.session.access_token,
        "loggedin_user_email":profile
    }


@fast_api_obj.post("/register")
def register(payload:dict):  #type annotation
    name = payload["name"]
    email = payload["email"]
    password = payload["password"]
    role = payload["role"]
    auth_user=supabase_obj.auth.admin.create_user({
        "email":email,
        "password":password,
        "email_confirm": True
    })
    user_id=auth_user.user.id
    print(auth_user)

    supabase_obj.table("profiles2").insert({"id":user_id,"name":name,"email":email,"role":role}).execute()
    return {
        "msg": "regi done succesfully"
    }
