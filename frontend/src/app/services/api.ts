import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private base = 'http://localhost:8000/api';
  constructor(private http: HttpClient) {}

  calculateFare(data: any) { return this.http.post(`${this.base}/calculate-fare`, data); }
  getRoutes()              { return this.http.get<any[]>(`${this.base}/routes`); }
  submitReport(data: any)  { return this.http.post(`${this.base}/reports`, data); }
}

