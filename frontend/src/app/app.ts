import { Component } from '@angular/core';
import { NavbarComponent }     from './components/navbar/navbar';
import { HeroComponent }       from './components/hero/hero';
import { CalculatorComponent } from './components/calculator/calculator';
import { RoutesPageComponent } from './components/routes-page/routes-page';
import { ReportFormComponent } from './components/report-form/report-form';
import { FooterComponent }     from './components/footer/footer';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [NavbarComponent, HeroComponent, CalculatorComponent,
            RoutesPageComponent, ReportFormComponent, FooterComponent],
  template: `
    <app-navbar></app-navbar>
    <app-hero></app-hero>
    <app-calculator></app-calculator>
    <app-routes-page></app-routes-page>
    <app-report-form></app-report-form>
    <app-footer></app-footer>
  `
})
export class AppComponent {}