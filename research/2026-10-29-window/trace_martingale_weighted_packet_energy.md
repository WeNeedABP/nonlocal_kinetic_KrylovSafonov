# Martingale-weighted focal packets and original color-energy payment

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law weighted Fourier theorem candidate; author checked,
independent audit requested. No unrestricted spatial density or Holder
conclusion is claimed.

Exact input read in full: CPG,
`trace_continuous_packet_spacetime_fourier_gain.md`, frozen
`5933342a3db130864381b9b01d020f9b7f76faea`, including its PTC
dependence and the real continuous-packet Schur estimate.

The new point is the cross-jump term created by a LIVE martingale weight.
It is paid by its original actual jump energy. The result also applies
to an arbitrary terminal L2 path weight through its conditional-
expectation martingale, without treating the tilted law as an actual law.

## MWP1. Setting and conclusions

Keep CPG1's actual kinetic law in any dimension and all its stable
characteristic assumptions. Let 0<beta<1 be its original PTC velocity-
projection exponent, and put p=1+sigma. Fix [a,b] subset (0,T).
Let M be any complex square-integrable martingale in the original
filtration. Then for every real xi with |xi|>=1,

    int_a^b |E[M_t exp(i xi.X_t)]|^2dt
         <=C_(a,b,T) E|M_T|^2 |xi|^(-beta/(1+sigma)).   (MWP1.1)

No initial phase moment, Markov property, Fourier representation of the
coefficient, or phase density is needed. The martingale may have a
continuous part or additional randomness. The proof uses only its
orthogonal projection onto the actual compensated velocity jumps.

In particular, for ANY H in L2(F_T),

    int_a^b |E[H exp(i xi.X_t)]|^2dt
         <=C E|H|^2 |xi|^(-beta/(1+sigma)).             (MWP1.2)

This follows by setting M_t=E[H|F_t]. Hilbert-space duality gives
the equivalent path-oscillation estimate: for every DETERMINISTIC
g in L2([a,b]),

    E|int_a^b g(t)exp(i xi.X_t)dt|^2
         <=C |xi|^(-beta/(1+sigma)) int_a^b|g(t)|^2dt.  (MWP1.3)

Random path-dependent time weights are not included in MWP1.3.
For example, choosing a weight that cancels exp(i xi.X_t) would
make such a generalization false.

## MWP2. The exact jump projection, without a representation assumption

Write N(dt,dw) for the actual velocity jump measure and
nu_t(dw)dt=K_t(w)dw dt for its predictable compensator. For real
martingales first, the map

    H_t(w) -> int_0^T int H_t(w)[N(dt,dw)-nu_t(dw)dt]

is an isometry from the predictable L2(P nu_t dt) space into L2(F_T).
Its image is closed. Project M_T-M_0 orthogonally onto this image.
This supplies a predictable integrand H_t(w) satisfying

    E int_0^T int |H_t(w)|^2 nu_t(dw)dt
          <=E|M_T-M_0|^2<=E|M_T|^2.                   (MWP2.1)

The residual is orthogonal to every such compensated jump integral.
For complex M apply the construction to real and imaginary parts;
the same squared norm estimate holds after summing them. This is
only a Hilbert projection, not a martingale representation theorem
for the entire original filtration.

The precise expected product identity needed later can be checked
directly from this projection. If a bounded smooth time-dependent
phase test psi has decomposition

    dpsi(t,Z_t)=Apsi(t,Z_t)dt
                    +int delta_w psi(t,Z_(t-))[N-nu dt],

with the displayed terms integrable on the fixed interval, then for
s0<=s

    E[M_s psi(s,Z_s)]-E[M_(s0) psi(s0,Z_(s0))]
      =int_(s0)^s E[M_r Apsi(r,Z_r)]dr
          +int_(s0)^s E int H_r(w)delta_w psi(r,Z_(r-))
                                                  nu_r(dw)dr. (MWP2.2)

Indeed replace M_s, M_(s0) and M_r inside each adapted expectation
by M_T using the martingale property. The terminal inner product
with the compensated jump integral is exactly the isometric inner
product with H from the orthogonal projection. This proof does not
need an additional claim about a continuous part of M. All local
versions follow by localization and the L2 bounds.

Put

    e_r=E int |H_r(w)|^2 nu_r(dw),       E0= int_0^T e_r dr.

Then E0<=A:=E|M_T|^2. In the special case M_t=I-U(t,Z_t), where
U(t,Z_t) is the exact continuous-field martingale in the sharp
construction, its jumps are -delta_w U. The compensated integral
of these jumps leaves a continuous martingale, orthogonal to the
jump-integral subspace. Therefore one may take H=-delta_w U and
e_r is precisely the ORIGINAL color jump-energy rate. No assertion
that the continuous martingale part of U vanishes is made.

## MWP3. The coefficient term retains the size of the live weight

Let N=|xi|>=1, e=xi/N, L=N^(1/p), tau=L^(-sigma), and fix a target
time window I_T=[t0,t0+tau], with s0=t0-tau in a buffered physical
strip. For T in I_T and s in [s0,T] put

    psi_(T,s)=exp(i[N e.X_s+N(T-s)e.V_s]),
    F_M(T,s)=E[M_s psi_(T,s)].

As in CPG, the phase cancels transport before expectation. Its
velocity frequency eta=N(T-s) belongs to [0,2L] on this triangle.
At a fixed s the active target times correspond, after dT=deta/N,
to an eta interval of length at most L.

Use CPG2's Schur estimate with the random variable M_s k_s(w).
Since |k_s(w)|<=Lambda and E|M_s|^2<=A, the coefficient drift in
MWP2.2 has packet norm

    ||1_(s<=T) E[M_s L_s psi_(T,s)]||_(L2(I_T))
              <=C sqrt(A) N^(-1/2)
                                  L^(sigma+(1-beta)/2). (MWP3.1)

The full mark integral is the same finite L^sigma integral as in
CPG3.2. The initial packet satisfies

    ||F_M(.,s0)||_(L2(I_T))
                    <=C sqrt(A)N^(-1/2)L^((1-beta)/2). (MWP3.2)

Both estimates retain the actual L2 size of M. For a sharp deficit
martingale with A=O(alpha), this is a genuine sqrt(alpha) factor.

## MWP4. The cross-jump term is paid by original energy

The extra term in MWP2.2 is

    C_s(T)=int (exp(i eta e.w)-1)
           E[H_s(w)k_s(w)exp(i[N e.X_s+eta e.V_s])]nu(dw),
    eta=N(T-s),       nu(dw)=|w|^(-d-sigma)dw.

For fixed w, CPG2 applies to the random variable H_s(w)k_s(w).
Its squared expectation norm is at most

    E|H_s(w)k_s(w)|^2<=Lambda E[|H_s(w)|^2 k_s(w)].

Minkowski in the packet variable, followed by Cauchy--Schwarz in
the FULL mark measure, gives

    ||1_(s<=T) C_s(T)||_(L2(I_T))
      <=C N^(-1/2)L^((1-beta)/2)
           int min(L|w|,1)
                    [E(|H_s(w)|^2 k_s(w))]^(1/2)nu(dw)
      <=C N^(-1/2)L^((1-beta+sigma)/2) sqrt(e_s).       (MWP4.1)

The last step uses

    int min(L|w|,1)^2 nu(dw)=C L^sigma.

Thus no mark cutoff or square-Dini coefficient cost is hidden in
the cross payment. If e_s is infinite on a time-null set, discard
that set; its time integral is finite by MWP2.1.

Integrating over s in the triangle interval of length 2tau and
using temporal Cauchy--Schwarz yields

    int_(s0)^(t0+tau) ||1_(s<=T)C_s(T)||_L2 ds
       <=C N^(-1/2)L^((1-beta)/2)
                         [int_(s0)^(t0+tau)e_s ds]^(1/2), (MWP4.2)

because tau L^sigma=1. The continuous part of M has no extra
covariation with the smooth test, as is also encoded by MWP2.2.

## MWP5. Window estimate and bounded-overlap summation

Integrate MWP2.2 from the common s0 to each target's own T, retaining
the mask 1_(s<=T). Minkowski, MWP3.1--2 and MWP4.2 give

    int_(I_T) |E[M_T exp(i N e.X_T)]|^2 dT
      <=C N^(-1)L^(1-beta)
                 [A+int_(s0)^(t0+tau)e_s ds]
      = C tau L^(-beta)
                 [A+int_(s0)^(t0+tau)e_s ds].          (MWP5.1)

Here T in the integrand is the varying target time; the A on the
right refers to the squared norm at the fixed GLOBAL horizon used
to define the martingale projection. These two time roles are distinct.

Partition [a,b] into successive target windows of length tau and
at most one shorter one, retaining a preceding tau buffer for each.
For large N, tau<=a/2, so all buffers stay in one positive-time strip.
The buffered triangle intervals overlap at most a fixed number of
times. Summing MWP5.1 therefore gives

    int_a^b |E[M_t exp(i N e.X_t)]|^2dt
       <=C L^(-beta)[(b-a+tau)A+tau E0]
       <=C_(a,b,T) A N^(-beta/p).                     (MWP5.2)

The remaining bounded N range is paid by
|E[M_t exp(i N e.X_t)]|^2<=A. This proves MWP1.1.
Short final windows use the same preceding buffer and enlarged
frequency interval, exactly as in CPG4--5.

## MWP6. Future weights, path oscillations, and sharp-family defect

For H in L2(F_T), its conditional-expectation martingale satisfies
E[M_t exp(i xi.X_t)]=E[H exp(i xi.X_t)]. MWP1.2 follows. The bounded
operator from L2(F_T) to L2([a,b]) in that formula has the adjoint
given, up to harmless conjugations, by

    g -> int_a^b g(t)exp(i xi.X_t)dt.

Equality of Hilbert operator norms proves MWP1.3. In particular taking
g(t)=exp(i omega t) gives an expected squared spacetime Fourier bound
for the individual path occupation, uniform in the deterministic time
frequency omega. This conclusion does not preserve the original
compensator under a terminal-event change of probability; it proves
the weighted Fourier estimate directly on the original law.

For the original sharp family let M_t=I-U(t,Z_t). MRP/OCM give

    sup_t E|I-U(t,Z_t)|^2<=C alpha,
    E int_0^T int |delta_w U(t,Z_t)|^2 K_t(w)dw dt<=C alpha.

The first assertion follows from the initial squared deficit and
the full martingale energy; the squared overshoot bound pays the
unclipped values. In MWP5.1 retain e_s as the original U jump energy.
Consequently

    int_a^b |E[(I-U(t,Z_t))exp(i xi.X_t)]|^2dt
                          <=C alpha |xi|^(-beta/p).    (MWP6.1)

The window version retains the local original energy integral
explicitly. This is an energy-compatible focal-packet constraint,
distinct from merely bounding an arbitrary coefficient by Lambda.

It does not pay the unrestricted positive-age coefficient revelation
or a collective nonlinear decoder. The Fourier exponent is still
below spatial L2 integrability, and the spatial color itself can
carry much more frequency mass than its small martingale defect.
Neither spatial occupation absolute continuity nor the exact full
kernel Holder estimate follows from MWP alone.
