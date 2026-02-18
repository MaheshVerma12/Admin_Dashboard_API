from repositories.license_repository import LicenseRepository 
from datetime import datetime 

class LicenseService:
    @staticmethod 
    def fetch_paginated_data(page_number, per_page):
        limit=per_page 
        offset=(page_number-1)*limit 

        try:
            data=LicenseRepository.fetch_paginated_data(limit, offset)
            total_count=LicenseRepository.count_all()

            return {
                "data": data,
                "total_count":total_count,
                "per_page":per_page,
                "current_page":page_number,
                "total_pages":(total_count)//(per_page) + (1 if (total_count % per_page) else 0)
            }
        
        except Exception as e:
            return str(e)
    
    @staticmethod 
    def update_license(license_id, data):
        try:
            expiry_date=datetime.fromisoformat(data["expiry_at"])
            LicenseRepository.update_license(
                license_id=license_id,
                cpu_cores=data["cpu_cores"],
                expiry_at=expiry_date 
            )

        except Exception as e:
            return str(e)
        
    @staticmethod 
    def delete_license(license_id):
        try:
            LicenseRepository.delete_license(license_id)

        except Exception as e:
            return str(e) 



        