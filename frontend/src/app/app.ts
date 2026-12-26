import { Component, ChangeDetectorRef, AfterViewInit, ElementRef, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { timeout } from 'rxjs';
import { SALES_DATA } from './sales-data';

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
export class App implements AfterViewInit {
  temperature: number | null = 30;
  prediction: number | null = null;
  predictedFor: number | null = null;
  loading = false;
  errorMessage = '';
  source = '';

  // Trained Linear Regression coefficients (scikit-learn, 497 records)
  private readonly slope = 21.4416;
  private readonly intercept = 44.2733;
  private apiUrl = 'http://127.0.0.1:8000/predict';

  @ViewChild('chart') chartRef?: ElementRef<HTMLCanvasElement>;

  constructor(
    private http: HttpClient,
    private cdr: ChangeDetectorRef
  ) {}

  ngAfterViewInit(): void {
    this.drawChart(null);
  }

  predictRevenue(): void {
    const temp = Number(this.temperature);
    this.errorMessage = '';

    if (this.temperature === null || !Number.isFinite(temp) || temp < 0 || temp > 50) {
      this.errorMessage = 'Enter a temperature between 0 and 50 °C.';
      return;
    }

    this.loading = true;

    // The live demo has no hosted backend, so it predicts instantly with
    // the trained model equation. Locally the FastAPI endpoint is used,
    // with the same equation as fallback if the backend is not running.
    const isLocal = ['localhost', '127.0.0.1'].includes(window.location.hostname);
    if (!isLocal) {
      this.showPrediction(temp, this.slope * temp + this.intercept, 'Trained model');
      return;
    }

    this.http.post<PredictionResponse>(this.apiUrl, { temperature: temp })
      .pipe(timeout(2500))
      .subscribe({
        next: (response) => this.showPrediction(temp, response.predicted_revenue, 'FastAPI backend'),
        error: () => this.showPrediction(temp, this.slope * temp + this.intercept, 'Trained model')
      });
  }

  private showPrediction(temp: number, revenue: number, source: string): void {
    this.prediction = revenue;
    this.predictedFor = temp;
    this.source = source;
    this.loading = false;
    this.drawChart(temp);
    this.cdr.detectChanges();
  }

  reset(): void {
    this.temperature = 30;
    this.prediction = null;
    this.predictedFor = null;
    this.errorMessage = '';
    this.drawChart(null);
  }

  private drawChart(mark: number | null): void {
    const canvas = this.chartRef?.nativeElement;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const W = canvas.width, H = canvas.height;
    const L = 56, R = 16, T = 16, B = 44;
    const X = (v: number) => L + (v / 50) * (W - L - R);
    const Y = (v: number) => H - B - (v / 1100) * (H - T - B);

    ctx.clearRect(0, 0, W, H);
    ctx.font = '12px Arial, sans-serif';
    ctx.strokeStyle = '#eceef4';
    ctx.fillStyle = '#9299a9';
    ctx.lineWidth = 1;
    for (let g = 0; g <= 1000; g += 250) {
      ctx.beginPath(); ctx.moveTo(L, Y(g)); ctx.lineTo(W - R, Y(g)); ctx.stroke();
      ctx.fillText(String(g), 14, Y(g) + 4);
    }
    for (let d = 0; d <= 50; d += 10) ctx.fillText(d + '°', X(d) - 8, H - 22);
    ctx.fillText('Temperature (°C)', W / 2 - 48, H - 6);
    ctx.save();
    ctx.translate(14, H / 2 + 24);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText('Revenue', 0, 0);
    ctx.restore();

    ctx.fillStyle = 'rgba(240,120,85,.45)';
    for (const [t, r] of SALES_DATA) {
      ctx.beginPath(); ctx.arc(X(t), Y(r), 2.6, 0, 7); ctx.fill();
    }

    ctx.strokeStyle = '#20243a';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(X(0), Y(this.intercept));
    ctx.lineTo(X(48), Y(this.slope * 48 + this.intercept));
    ctx.stroke();

    if (mark !== null) {
      const py = this.slope * mark + this.intercept;
      ctx.fillStyle = '#f07855';
      ctx.beginPath(); ctx.arc(X(mark), Y(py), 8, 0, 7); ctx.fill();
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 3;
      ctx.stroke();
    }
  }
}
