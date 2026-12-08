#include <stdio.h>
#include <cmath>

const double PI      = acos(-1.0);
const double G       = 6.6743e-11;
const double M_SUN   = 1.989e30;
const double M_EARTH = 5.972e24;
const double M_TESLA = 1250.0;      
const double AU      = 1.496e11;     // meters

// Orbital elements from your snippet
const double A_TESLA_AU     = 1.3251;
const double ECC_TESLA      = 0.2559073;
const double PERIOD_TESLA_D = 557.165;
const double OMEGA_DEG      = 316.92;
const double ARG_PERI_DEG   = 177.75;

const int N = 3; // 0: Sun, 1: Earth, 2: Tesla

struct Body {
    const char* name;
    double x, y;
    double vx, vy;
    double ax, ay;
    double m;
};

double solveKepler(double M, double e) {
    M = fmod(M + PI, 2.0 * PI);
    if (M < 0.0) M += 2.0 * PI;
    M -= PI;

    double E = (e < 0.8) ? M : PI;
    for (int iter = 0; iter < 30; iter++) {
        double f = E - e * sin(E) - M;
        double f_prime = 1.0 - e * cos(E);
        double delta = f / f_prime;
        E -= delta;
        if (fabs(delta) < 1e-12) break;
    }
    return E;
}

// Initialize Roadster state (in SI units: m and m/s) at `days_since_periapsis`
void initTeslaFromElements(Body& tesla, double days_since_periapsis) {
    double a = A_TESLA_AU * AU;
    double e = ECC_TESLA;
    double mu = G * M_SUN;

    double n_per_day = 2.0 * PI / PERIOD_TESLA_D;
    double M = n_per_day * days_since_periapsis;
    double E = solveKepler(M, e);

    double cosE = cos(E);
    double sinE = sin(E);
    double sqrt_1_e2 = sqrt(1.0 - e * e);
    double r = a * (1.0 - e * cosE);

    // Position and velocity in orbital frame
    double x_orb = a * (cosE - e);
    double y_orb = a * sqrt_1_e2 * sinE;

    double v_factor = sqrt(mu * a) / r;
    double vx_orb = -v_factor * sinE;
    double vy_orb =  v_factor * sqrt_1_e2 * cosE;

    // Rotate into 2D ecliptic frame by varpi = Omega + arg_peri
    double varpi = (OMEGA_DEG + ARG_PERI_DEG) * PI / 180.0;
    double c = cos(varpi);
    double s = sin(varpi);

    tesla.x  = x_orb * c - y_orb * s;
    tesla.y  = x_orb * s + y_orb * c;
    tesla.vx = vx_orb * c - vy_orb * s;
    tesla.vy = vx_orb * s + vy_orb * c;
    tesla.ax = 0.0;
    tesla.ay = 0.0;
    tesla.m  = M_TESLA;
}

void calcAccelerations(Body* b) {
    for (int i = 0; i < N; i++) {
        b[i].ax = 0.0;
        b[i].ay = 0.0;
    }

    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            double dx = b[j].x - b[i].x;
            double dy = b[j].y - b[i].y;
            double r2 = dx * dx + dy * dy;
            double r3 = r2 * sqrt(r2);
            if (r3 < 1e-20) continue;

            double k = G / r3;
            b[i].ax += k * b[j].m * dx;
            b[i].ay += k * b[j].m * dy;
            b[j].ax -= k * b[i].m * dx;
            b[j].ay -= k * b[i].m * dy;
        }
    }
}

void stepVerlet(Body* b, double dt) {
    for (int i = 0; i < N; i++) {
        b[i].x += b[i].vx * dt + 0.5 * b[i].ax * dt * dt;
        b[i].y += b[i].vy * dt + 0.5 * b[i].ay * dt * dt;
    }

    double ax0[N], ay0[N];
    for (int i = 0; i < N; i++) {
        ax0[i] = b[i].ax;
        ay0[i] = b[i].ay;
    }

    calcAccelerations(b);

    for (int i = 0; i < N; i++) {
        b[i].vx += 0.5 * (ax0[i] + b[i].ax) * dt;
        b[i].vy += 0.5 * (ay0[i] + b[i].ay) * dt;
    }
}

int main() {
    Body b[N];

    double v_earth = sqrt(G * M_SUN / AU);
    b[0] = {"Sun",   0.0, 0.0, 0.0, 0.0,      0.0, 0.0, M_SUN};
    b[1] = {"Earth", AU,  0.0, 0.0, v_earth,  0.0, 0.0, M_EARTH};
    b[2].name = "Tesla";

    // Start Roadster at periapsis (days_since_periapsis = 0.0)
    initTeslaFromElements(b[2], 0.0);
    calcAccelerations(b);

    const double dt = 3600.0;                
    const int years = 100;
    const int steps_per_year = 365 * 24;
    const int total_steps = years * steps_per_year;

    printf("%-5s | %-10s %-10s | %-10s %-10s | %-10s | %-12s\n",
           "Year", "x_E (AU)", "y_E (AU)", "x_T (AU)", "y_T (AU)", "r_T (AU)", "Dist_ET (AU)");
    printf("------+----------------------+----------------------+------------+-------------\n");

    for (int s = 1; s <= total_steps; s++) {
        stepVerlet(b, dt);

        if (s % steps_per_year == 0) {
            int year = s / steps_per_year;
            double r_tesla_au = sqrt(b[2].x * b[2].x + b[2].y * b[2].y) / AU;
            double dx_et = b[2].x - b[1].x;
            double dy_et = b[2].y - b[1].y;
            double dist_et_au = sqrt(dx_et * dx_et + dy_et * dy_et) / AU;

            printf("%-5d | %10.4f %10.4f | %10.4f %10.4f | %10.4f | %12.4f\n",
                   year,
                   b[1].x / AU, b[1].y / AU,
                   b[2].x / AU, b[2].y / AU,
                   r_tesla_au,
                   dist_et_au);
        }
    }

    return 0;
}