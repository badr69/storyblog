from app.db.psql import get_db_connection
from datetime import datetime

class PostModel:
    def __init__(self, id, title, content, user_id, username=None, created_at=None, updated_at=None):
        self.id = id
        self.title = title
        self.content = content
        self.user_id = user_id
        self.username = username  # Nom de l'auteur
        self.created_at = created_at
        self.updated_at = updated_at

    # ========== GETTERS ==========

    @classmethod
    def get_post_by_id(cls, post_id):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT p.id, p.title, p.content, p.user_id, u.username, p.created_at, p.updated_at
                FROM posts p
                LEFT JOIN users u ON p.user_id = u.id
                WHERE p.id = %s
            """, (post_id,))
            row = cur.fetchone()
            return cls(*row) if row else None
        except Exception as e:
            print(f"[get_post_by_id error]: {e}")
            return None
        finally:
            if cur: cur.close()
            if conn: conn.close()

    @classmethod
    def list_all_posts(cls):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT p.id, p.title, p.content, p.user_id, u.username, p.created_at, p.updated_at
                FROM posts p
                LEFT JOIN users u ON p.user_id = u.id
            """)
            rows = cur.fetchall()
            return [cls(*row) for row in rows]
        except Exception as e:
            print(f"[list_all_posts error]: {e}")
            return []
        finally:
            if cur: cur.close()
            if conn: conn.close()

    @classmethod
    def list_posts_by_user(cls, user_id):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT p.id, p.title, p.content, p.user_id, u.username, p.created_at, p.updated_at
                FROM posts p
                LEFT JOIN users u ON p.user_id = u.id
                WHERE p.user_id = %s
            """, (user_id,))
            rows = cur.fetchall()
            return [cls(*row) for row in rows]
        except Exception as e:
            print(f"[list_posts_by_user error]: {e}")
            return []
        finally:
            if cur: cur.close()
            if conn: conn.close()

    # ========== CREATE / UPDATE / DELETE ==========

    @staticmethod
    def create_post(title, content, user_id):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO posts (title, content, user_id, created_at, updated_at)
                VALUES (%s, %s, %s, NOW(), NOW())
                RETURNING id
            """, (title, content, user_id))
            post_id = cur.fetchone()[0]
            conn.commit()
            return post_id
        except Exception as e:
            print(f"[create_post error]: {e}")
            if conn: conn.rollback()
            return None
        finally:
            if cur: cur.close()
            if conn: conn.close()

    @staticmethod
    def update_post(post_id, title, content):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                UPDATE posts
                SET title = %s,
                    content = %s,
                    updated_at = NOW()
                WHERE id = %s
            """, (title, content, post_id))
            if cur.rowcount == 0:
                return False
            conn.commit()
            return True
        except Exception as e:
            print(f"[update_post error]: {e}")
            if conn: conn.rollback()
            return False
        finally:
            if cur: cur.close()
            if conn: conn.close()

    @staticmethod
    def delete_post(post_id):
        conn = cur = None
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("DELETE FROM posts WHERE id = %s", (post_id,))
            conn.commit()
            return cur.rowcount > 0
        except Exception as e:
            print(f"[delete_post error]: {e}")
            if conn: conn.rollback()
            return False
        finally:
            if cur: cur.close()
            if conn: conn.close()
