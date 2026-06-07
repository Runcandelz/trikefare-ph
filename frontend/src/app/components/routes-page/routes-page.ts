import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../services/api';

@Component({
  selector: 'app-routes-page',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './routes-page.html',
  styleUrls: ['./routes-page.css']
})
export class RoutesPageComponent implements OnInit {
  routes: any[] = []; loading = true;
  constructor(private api: ApiService) {}

  ngOnInit() {
    this.api.getRoutes().subscribe({
      next: (d: any) => { this.routes = d; this.loading = false; },
      error: () => { this.loading = false; }
    });
  }

  getFare(km: number) { return (13 + Math.max(0, km - 1) * 1.80).toFixed(2); }
}