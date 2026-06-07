import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api';

@Component({
  selector: 'app-calculator',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './calculator.html',
  styleUrls: ['./calculator.css']
})
export class CalculatorComponent {
  distance = 2.5; passengers = 1; isNight = false;
  result: any = null; loading = false;
  constructor(private api: ApiService) {}

  calculate() {
    this.loading = true;
    this.api.calculateFare({ distance_km: this.distance, passengers: this.passengers, is_night: this.isNight })
      .subscribe({
        next: (d: any) => { this.result = d; this.loading = false; },
        error: () => { this.loading = false; }
      });
  }
}