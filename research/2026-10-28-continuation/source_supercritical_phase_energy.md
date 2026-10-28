# Actual phase occupation has energy above dimension one when sigma>1

Date: 2026-10-28. Author: /root/l1_quantile; /root independently
reconstructed the excursion-count and stopping-interval mechanism.
Status: complete auxiliary actual-source theorem; independent audit
requested. This does not transfer the free radial-projection theorem
to curved kinetic paths and does not resolve the saved label problem.

## SPE1. Precise statement

Let (X,V) be a real conservative actual kinetic law on [0,T], X'=V,
with continuous AC X, finite cadlag V, no continuous velocity
martingale part, zero symmetric-truncation drift, and predictable
increment-even compensator

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    1<sigma<2.

No initial moment, Markov property, spatial density, or regularity of
the predictable coefficient is assumed. Define the finite time-erased
phase occupation

    m(A)=E integral_0^T 1_A(X_t,V_t) dt.

Set

    alpha = sigma-1+1/sigma > 1.

For every 0<c<C<infinity, let m_[c,C] be m restricted to the velocity
band c<=v<=C. There is a finite constant A(c,C,T,lambda,Lambda,sigma)
such that, for every phase center z and 0<r<=1,

    m_[c,C](B(z,r)) <= A r^alpha.                       (SPE1.1)

The same holds for each negative band -C<=v<=-c. Consequently these
band restrictions have finite Euclidean s-energy for every 1<s<alpha.
By MFC1, m{v=0}=0. Thus m is carried by countably many compact pieces
whose restrictions have finite s-energy for any one fixed 1<s<alpha.
In particular m annihilates every Borel phase set of Hausdorff
dimension strictly less than alpha, including every set of dimension
at most one. These conclusions concern m, not every fixed-time phase
marginal.

## SPE2. Uniform conditional maximal first moment

For every stopping time S<=T and deterministic h>0, freeze V at T
when an interval extends beyond T. Then

    E[sup_(0<=u<=h) |V_(S+u)-V_S| | F_S]
        <= C_0 h^(1/sigma).                            (SPE2.1)

Here and below constants are deterministic and independent of V_S.
To prove this, put R=h^(1/sigma) and split the increments after S
into the compensated jumps |w|<=R and the jumps |w|>R. Increment
symmetry makes the truncation drifts zero at every radius. Conditional
quadratic variation of the small-jump martingale is at most

    C Lambda h R^(2-sigma).

Conditional Doob and Cauchy--Schwarz bound its expected supremum by
C(h R^(2-sigma))^(1/2). The expected total absolute size of the large
jumps is at most

    C Lambda h integral_R^infinity u^(-sigma)du
        <= C Lambda h R^(1-sigma).

Both bounds are C R. The large-jump first moment is precisely where
sigma>1 is used. The proof uses the original compensator at stopping
times; it does not require independent increments or a Markov law.
The frozen extension has zero compensator after T and therefore
preserves this upper-bound argument.

## SPE3. A velocity-ball occupation bound on an arbitrary stopping interval

Let S<=D<=min(S+h,T) be stopping times, let a be deterministic, and
let r>0. Then

    E[integral_S^D 1_{|V_t-a|<=r}dt | F_S]
        <= C_1 r^(sigma-1) h^(1/sigma).                 (SPE3.1)

Use the smooth convex 1-Lipschitz function

    eta_r(v)=sqrt((v-a)^2+r^2).

Its original symmetric generator is nonnegative everywhere. When
|v-a|<=r, retain only the annulus 4r<=|w|<=8r. On this annulus,

    eta_r(v+w)+eta_r(v-w)-2eta_r(v)
        >= 2|w|-2 sqrt(2) r >= (8-2 sqrt(2))r.

The stable lower bound consequently gives

    L_t eta_r(V_(t-)) >= c_1 r^(1-sigma)
                              1_{|V_(t-)-a|<=r}.       (SPE3.2)

Optional sampling of the jump Ito formula gives

    E[integral_S^D L_t eta_r(V_(t-))dt | F_S]
       = E[eta_r(V_D)-eta_r(V_S) | F_S]
       <= E[|V_D-V_S| | F_S]
       <= C_0 h^(1/sigma).

All terms are legitimate without an initial moment. One can first
localize V_S and the martingale, then pass to the limit: eta_r is
1-Lipschitz, its small-jump second derivative is bounded for this fixed
r, and the full large-jump first moment is finite. The difference of
its endpoint values is bounded in absolute value by the integrable
maximal increment in (SPE2.1). Nonnegative generator terms permit
Fatou in the needed direction; equality can alternatively be recovered
from the integrable compensated small- and large-jump formula. Since
V_t=V_(t-) for dt-a.e. t along each path, (SPE3.2) proves (SPE3.1).

## SPE4. Finite expected number of bounded positive-velocity excursions

Fix 0<c<C. Work with the extension frozen after T. Start an excursion
at the first entrance into the closed inner band [c,C]; end it at the
first exit from the open outer band (c/2,2C). Repeat after that exit.
Write the start and end times as S_n,E_n, allowing infinity. The usual
debut definitions for the adapted cadlag process give stopping times;
right continuity places every finite S_n in the inner band. The
positive gap between the two band boundaries makes the active
intervals disjoint. All times with V_t in [c,C] belong to these active
intervals, apart from harmless endpoints.

Choose h_0>0 so that

    C_0 h_0^(1/sigma) <= c/4.

At S_n, exiting the outer band requires a velocity increment of
absolute size at least c/2. Markov's inequality and (SPE2.1) imply

    P(E_n-S_n>=h_0 | F_(S_n)) >= 1/2,

on {S_n<=T}. Hence

    E[min(E_n-S_n,h_0) | F_(S_n)] >= h_0/2.

The intervals [S_n,min(E_n,S_n+h_0)] with S_n<=T are disjoint and lie
in [0,T+h_0]. Tonelli therefore gives

    E N_T <= 2(T+h_0)/h_0,
    N_T = number of n with S_n<=T.                      (SPE4.1)

Freezing after T is used only for this upper-bound count argument,
so starts near T are included. No lower ellipticity is asserted for
the extension. In particular N_T is finite almost surely.

## SPE5. A phase ball occupies one short stopping interval per excursion

Fix x_0,a and r>0. During [S_n,E_n), X increases at speed at least
c/2. Its visits to [x_0-r,x_0+r] therefore form at most one interval,
of length at most 4r/c. That interval can be delimited by stopping
times A_n,D_n: first enter the spatial window after S_n, and stop at
its upper boundary, E_n, or T, whichever occurs first. If the window
is already behind X at S_n, or is not reached before E_n or T, set
A_n=D_n. Continuity and monotonicity of X on the excursion justify
these conventions and ensure

    S_n<=A_n<=D_n<=min(A_n+4r/c,T)

whenever S_n<=T. Equivalently one may use first upward hitting times
clipped at E_n and T, with an empty interval in the two degenerate
cases. The events specifying the degenerate cases are determined at
the corresponding clipped entrance time.

Applying (SPE3.1) at A_n with h=4r/c, conditioning and then integrating,
gives

    E integral_(S_n)^(E_n wedge T)
        1_{|X_t-x_0|<=r, |V_t-a|<=r}dt
      <= C_1 (4/c)^(1/sigma) r^alpha P(S_n<=T),

with the left side defined as zero for S_n>T. This estimate may count
velocities in the larger band; that only enlarges the quantity needed.
Summing, using (SPE4.1), and using coverage of times in the inner band
proves the same bound for m_[c,C] of the phase square of radius r.
The Euclidean ball is contained in that square, proving (SPE1.1).

The negative-band proof applies the same argument to (-X,-V). Its
compensator retains the increment-even stable bounds.

## SPE6. Energy, dimension, and exact remaining limitations

For nu=m_[c,C], the layer-cake identity and (SPE1.1) give, for s<alpha,

    I_s(nu)
      = s integral nu(dz) integral_0^infinity
                              nu(B(z,r)) r^(-s-1)dr
      <= C nu(R^2) integral_0^1 r^(alpha-s-1)dr
           + nu(R^2)^2 < infinity.

Restricting to compact boxes preserves this bound. The countable
positive and negative bands cover m-almost all phase points because
MFC1 gives integral P(V_t=0)dt=0. Taking disjoint restrictions if
desired yields the asserted countable compact energy decomposition.
Finite s-energy annihilates every set of Hausdorff dimension less
than s; choosing 1<s<alpha proves in particular the dimension-at-most-
one null-set statement. No unsupported passage from sigma-finite-H^1
diffuseness to energy is involved.

The exponent alpha need not be sharp. Its strict excess over one is
(sigma-1)^2/sigma. At sigma=1 the convex entropy source and first-moment
estimate used here no longer provide a positive exponent excess;
for sigma<1 the large-jump first moment also diverges. Neither range
is covered by this theorem. PCD supplies a different, weaker phase
length-diffuseness statement when sigma<1.

FRE's audited radial-projection theorem applies to straight free paths
whose INITIAL phase measure has a suitable energy decomposition. SPE
instead concerns the time-erased phase occupation of an actual curved
kinetic law. It supplies genuine actual-source phase dimension, but
neither makes every fixed-time law finite-energy nor changes the
actual crossing-time map into the free radial map. Those transfer
obligations remain unproved. Ordinary full phase absolute continuity,
spatial Lp estimates, and the original general Holder theorem are
not claimed.
