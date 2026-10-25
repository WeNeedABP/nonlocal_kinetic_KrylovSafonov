# A small inverse power of the full many-copy kinetic radius

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary candidate, author checked; separate review
pending.** This combines MKL's full kinetic gauge with MFS's small inverse
power. Its new content is a full-generator inequality retaining position
dependence. The terminal bound below also follows from MFS's velocity-only
bound, since the full radius dominates velocity spread; it is not claimed
as a stronger independent anti-concentration theorem.

Use MKL's notation and radius

    p=1+sigma, rho=|U|, xi=|Y|,
    R=(epsilon^(2p)+rho^(2p)+xi^2)^(1/(2p)).

Fix 0<beta<1. There are structural N and c>0 such that the actual
single-block full kinetic generator satisfies

    A R^(-beta)<=-c lambda N R^(-beta-sigma).       (MKI1)

The coefficient and fixed-block assumptions are exactly MKL1. No spatial
rank-selection terms are included.

## MKI1 — Exact good-block inverse-power sign

The same threshold |U_i|^2<=a_N^2 rho^2/4 leaves at most eight bad blocks.
For a good block, normalize the two receiving pure velocity squares as

    A_+=1+t^2+2ct, A_-=1+t^2-2ct, |c|<=1/2.

For beta=1, put a=1+t^2 and B=a^2-4c^2t^2>=1+t^2+t^4>=a. Then

    (A_+^(-1/2)+A_-^(-1/2))^2
       =2a/B+2/sqrt(B)<=4.

Convexity in beta between beta=0 and beta=1 therefore proves
A_+^(-beta/2)+A_-^(-beta/2)<=2 for every beta in [0,1]. Thus the pure
inverse velocity radius has a nonpositive centered increment at a good
block, at every jump size.

To transfer this to the full kinetic gauge, put z=rho^2 and
B_0=epsilon^(2p)+xi^2. If y=z^(-beta/2), then

    (z^p+B_0)^(-beta/(2p))
       =f(y)=y(1+B_0 y^k)^(-1/k),    k=2p/beta.

The function f is increasing and concave:

    f'(y)=(1+B_0 y^k)^(-1-1/k)>0,
    f''(y)=-(k+1)B_0 y^(k-1)(1+B_0 y^k)^(-2-1/k)<=0.

Apply concavity to the average of the two receiving pure inverse radii,
then monotonicity to the good-block inequality. This proves a nonpositive
centered increment of R^(-beta). Zero-radius cases follow by continuity.
On 4R<=a_N|w|<=5R, both receiving radii are at least3R, so the centered
increment is at most -2(1-3^(-beta))R^(-beta). Consequently each good
block contributes at most -lambda g_beta(a_N/R)^sigma R^(-beta),
where g_beta>0 is the explicit stable annulus constant.

## MKI2 — Bad blocks and transport

Every bad block has positive generator part at most
C_(d,sigma,beta) Lambda(a_N/R)^sigma R^(-beta). The three-range proof
is the inverse-power version of MKL3. For a_N|w|<=R/4 the receiving gauge
stays at least3R/4, and the velocity Hessian of R^(-beta) is bounded by
C R^(-beta-2), giving an integrable O(|w|^2) centered difference.
On R/4<=a_N|w|<=4R, with t=a_N|w|/R and b=rho/R in [0,1], each
receiving inverse radius is at most R^(-beta)|t-b|^(-beta). The translated
one-dimensional power singularity has a uniformly finite radial integral
on [1/4,4] because beta<1. Beyond4R/a_N both increments are negative.

MKL's exact transport bound gives

    |T R^(-beta)|<= (beta/p)R^(-beta-sigma).

Summing N-8 favorable blocks, at most eight bad blocks, and this transport
cost proves MKI1 after increasing structural N. This is an upper-generator
inequality; it is not obtained from the wrong sign of an exponential
convex-chain inequality.

## MKI3 — Actual fixed-block consequence and limitation

For each fixed epsilon>0 the test R^(-beta) is bounded, C2 in velocity,
smooth in position, and its full generator is bounded by an epsilon-
dependent constant. On an existing nonexplosive fixed-block process,
bounded-test Dynkin and localization give an absolutely continuous
y_epsilon(t)=E R_t^(-beta) satisfying

    y_epsilon'<=-c lambda N y_epsilon^(1+sigma/beta).

Jensen and scalar ODE integration imply

    E R_t^(-beta)<=C t^(-beta/sigma), t>0,
    E integral_(t_0)^T R_t^(-beta-sigma)dt<=C t_0^(-beta/sigma).

These bounds pass as epsilon decreases by monotone convergence and need
no initial inverse moment. They are asserted for full stable bounds at
all jump sizes. A truncated generator has only the local version when
5R<=a_N J; no global coming-down ODE is inferred from that local statement.

The terminal/occupation bounds are already implied by MFS's stronger
velocity-only inverse spread bound. The useful additional identity is the
pointwise full kinetic sign, for possible future spatial localization.
Rank-selected membership changes and their boundary sources remain
uncontrolled, and no projected occupation or Holder conclusion follows.
