from app.models.role_model import RoleModel

class RoleService:

    @staticmethod
    def list_all_roles():
        """Récupère tous les rôles"""
        return RoleModel.list_all_roles()

    @staticmethod
    def get_role_by_id(role_id):
        """Récupère un rôle par son ID"""
        return RoleModel.get_role_by_id(role_id)

    @staticmethod
    def create_role(name):
        """Crée un rôle"""
        return RoleModel.create_role(name)

    @staticmethod
    def update_role(role_id, name):
        """Met à jour un rôle"""
        return RoleModel.update_role(role_id, name)

    @staticmethod
    def delete_role(role_id):
        """Supprime un rôle"""
        if role_id == 1:
            return False
        return RoleModel.delete_role(role_id)
