import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api';

@Component({
  selector: 'app-report-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './report-form.html',
  styleUrls: ['./report-form.css']
})
export class ReportFormComponent {
  form = { plate_number: '', route_name: '', incident_type: '', description: '' };
  submitted = false; loading = false;

  incidentTypes = [
    { value: 'overcharging',       icon: '💸', label: 'Overcharging' },
    { value: 'refusal_of_service', icon: '🚫', label: 'Refusal' },
    { value: 'reckless_driving',   icon: '🏎️', label: 'Reckless Driving' },
    { value: 'discourtesy',        icon: '😤', label: 'Discourtesy' },
    { value: 'other',              icon: '📋', label: 'Other' },
  ];

  constructor(private api: ApiService) {}

  submit() {
    if (!this.form.incident_type || !this.form.description) {
      alert('Please select an incident type and describe what happened.');
      return;
    }
    this.loading = true;
    this.api.submitReport(this.form).subscribe({
      next: () => { this.submitted = true; this.loading = false; },
      error: () => { alert('Submission failed. Try again.'); this.loading = false; }
    });
  }
}