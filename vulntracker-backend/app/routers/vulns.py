from fastapi import APIRouter, HTTPException
from datetime import datetime
from app.schemas import Vulnerability, VulnerabilityCreate, VulnerabilityUpdate, SeverityEnum, StatusEnum
from app.database import vulnerabilities, current_id
from typing import Optional

router = APIRouter()

@router.post("/", response_model = Vulnerability)
def create_vulnerability(vuln: VulnerabilityCreate):
    global current_id
    
    new_vuln = Vulnerability(
        id = current_id,
        title = vuln.title,
        cwe = vuln.cwe,
        severity = vuln.severity,
        status = vuln.status,
        affected_url = vuln.affected_url,
        created_at = datetime.utcnow(),
        updated_at = datetime.utcnow()
    )
    
    vulnerabilities.append(new_vuln)
    current_id += 1
    
    return new_vuln

@router.get("/", response_model=list[Vulnerability])
def list_vulnerabilities(
    skip: int = 0,
    limit: int = 10,
    severity: Optional[SeverityEnum] = None,
    status: Optional[StatusEnum] = None   
):
    results =  vulnerabilities
    
    if severity:
        results = [v for v in results if v.severity == severity]
        
    if status:
        results = [v for v in results if v.status == status]
        
    return results[skip: skip + limit]

@router.get("/{vuln_id}", response_model=Vulnerability)
def get_vulnerability_by_id(vuln_id: int):
    for vuln in vulnerabilities:
        if vuln.id == vuln_id:
            return vuln
    raise HTTPException(status_code=404, detail="Vulnerability not found")


@router.delete("/{vuln_id}")
def delete_vulnerability(vuln_id: int):
    for vuln in vulnerabilities:
        if vuln.id == vuln_id:
            vulnerabilities.remove(vuln)
            return {"message": "Deleted successfully"}

    raise HTTPException(status_code=404, detail="Vulnerability not found")

@router.put("/{vuln_id}", response_model=Vulnerability)
def update_vulnerability(vuln_id: int, updated: VulnerabilityCreate):
    for vuln in vulnerabilities:
        if vuln.id == vuln_id:
            vuln.title = updated.title
            vuln.cwe = updated.cwe
            vuln.severity = updated.severity
            vuln.status = updated.status
            vuln.affected_url = updated.affected_url
            vuln.updated_at = datetime.utcnow()
            return vuln

    raise HTTPException(status_code=404, detail="Vulnerability not found")

@router.patch("/{vuln_id}", response_model=Vulnerability)
def patch_vulnerability(vuln_id: int, updated: VulnerabilityUpdate):
    for vuln in vulnerabilities: 
        if vuln.id == vuln_id:
          if updated.title is not None:
                vuln.title = updated.title
          if updated.cwe is not None:
                vuln.cwe = updated.cwe

          if updated.severity is not None:
                vuln.severity = updated.severity

          if updated.status is not None:
                vuln.status = updated.status

          if updated.affected_url is not None:
                vuln.affected_url = updated.affected_url

          vuln.updated_at = datetime.utcnow()
          return vuln

    raise HTTPException(status_code=404, detail="Vulnerability not found")  