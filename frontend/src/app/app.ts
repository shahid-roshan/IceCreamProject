
import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

interface PredictionResponse {
  temperature: number;
  predicted_revenue: number;
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  temperature: number | null = 30;
  prediction: number | null = null;
  loading = false;
  errorMessage = '';

  private apiUrl = 'http://127.0.0.1:8000/predict';

  constructor(
    private http: HttpClient,
    private cdr: ChangeDetectorRef
  ) {}

  predictRevenue(): void {
    const temp = Number(this.temperature);

    this.prediction = null;
    this.errorMessage = '';

    if (
      this.temperature === null ||
      !Number.isFinite(temp) ||
      temp < 0 ||
      temp > 50
    ) {
      this.errorMessage = 'Enter temperature between 0 and 50.';
      return;
    }

    this.loading = true;

    this.http.post<PredictionResponse>(this.apiUrl, {
      temperature: temp
    }).subscribe({
      next: (response) => {
        this.prediction = response.predicted_revenue;
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (error) => {
        console.error('Prediction Error:', error);
        this.errorMessage = 'Prediction failed. Check backend connection.';
        this.loading = false;
        this.cdr.detectChanges();
      }
    });
  }

  reset(): void {
    this.temperature = 30;
    this.prediction = null;
    this.errorMessage = '';
  }
}
