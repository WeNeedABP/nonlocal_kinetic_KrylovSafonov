# Full stable Brier covariance current and the exact time-scale rectangle

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **BRC28**, version 1.
Status: complete proposed original-row first-variation bounds and
time/auxiliary-flow consequence. Independent audit requested.
The quantitative rectangle closure and the original target remain open.

## 1. Kernel, original colors and entropy conventions

Use FRA's exact two-oblique stable convolution K_h, 0<h<=1, with its
fixed second family b2=1,a2=lambda/4 and any 0<b1<1/2. SKR28 v2 supplies,
uniformly in b1, the relative derivative and translation estimates

    |D_(D_a e) K_h|<=C kappa K_h,
    K_h(y+D_a w)/K_h(y)<=C(1+kappa|w|)^M,
    kappa=h^(-1/sigma), M=2(d+sigma),                  (BRC1)

for a=0,1,2, with D0w=(0,w), Da(h)w=(-b_a h w,w).
The small-translation ratio is exp(C kappa|w|).
The same bounds hold after convolution against any positive measure.

Let mu_i be the unchanged original colored measures at one actual
physical time, P_i=K_h*mu_i, P=P0+P1, u=P1/P, U=u(1-u).
For each actual even mark label q(z,w) in [ell,Upsilon], with ell>0,
put

    N_i^w=K_h*(q(.,w)mu_i), A_i^w=N_i^w/P_i,
    A^w=(N0^w+N1^w)/P,
    W^w=P U(A1^w-A0^w).                              (BRC2)

The original mark is retained. History-dependent labels can be
carried on the same latent source measure. There is no finite-factor
hypothesis and no replacement process.

For delta=0 use Shannon binary entropy
H0=P log P-P0 log P0-P1 log P1.
For 0<delta<=min(1/2,sigma/(2M)), use CSP's concave entropy H_delta
with r=1+delta; any fixed linear monotone repair leaves every paired
identity below unchanged. Write

    E_delta=int H_delta,       M_r=int P^r,
    B_delta=int P^r U.

At delta=0, r=1 and B0 is the ordinary unnormalized Brier overlap.
The exact Euler defect for delta>0 is

    Delta=P^r k_delta(u),
    k_delta(u)=u^r+(1-u)^r-2^(-delta),
    0<=k_delta<=delta log 2.                          (BRC3)

Set Delta=0 for Shannon.

## 2. Posterior derivatives carry the Brier weight

BRC1 gives, in any declared direction of unit mark size,

    |D log P_i|+|D log P|<=C kappa,
    |D u|<=C kappa U,
    |D A_i^w|+|D A^w|<=C Upsilon kappa.              (BRC4)

The coefficient bound follows by differentiating its numerator and
denominator: |D N_i^w|<=C kappa N_i^w, and A_i^w<=Upsilon.
It is uniform over the measurable mark label.

Since |D(PU)|<=C kappa PU, the actual covariance numerator satisfies

    |W^w|<=C Upsilon PU,
    |D W^w|<=C Upsilon kappa PU.                    (BRC5)

In particular a small translation a=D0w, eta=kappa|w|<=1, has

    |W^w(y+a)-W^w(y)|
                  <=C Upsilon eta P(y)U(y).          (BRC6)

All positive posterior quantities along the segment are comparable
by BRC1. This is the step that retains U rather than replacing it
by the total population.

## 3. Full-mark covariance current

Define

    Z0=log(P1/P0),
    Z_delta=(P1^delta-P0^delta)/delta  (delta>0).

The entropy gradient difference is -r Z_delta, with r=1 at delta=0.
The actual covariance current is exactly

    J_cov=(r/2) int int
       [Z_delta(y+D0w)-Z_delta(y)]
       [W^w(y+D0w)-W^w(y)] nu(dw)dy.                 (BRC7)

This is CAC's paired orientation and factor, now for all marks.

For eta<=1, BRC4--6 give a bound on the absolute integrand integral
by C Upsilon eta^2 B_delta. For eta>=1, the kernel ratio gives

    |delta_w Z0|<=C log(e+eta).

Also integral |delta_w W^w|<=C Upsilon B0. Hence the Shannon
large-mark contribution is at most
C Upsilon log(e+eta) B0.

For delta>0, the elementary scalar estimate
|a^delta-b^delta|/delta<=max(a^delta,b^delta)|log(a/b)|
and BRC1 give instead

    int |delta_w Z_delta delta_w W^w|
      <=C Upsilon (1+eta)^(M delta)
                         log(e+eta) B_delta.         (BRC8)

To check the cross products, compare P(y)^delta with
P(y+D0w)^delta using the SAME kernel ratio, then translate the
integral of P^delta |W^w|. No original-density lower bound is used.

Radial integration of eta^2 at zero and
(1+eta)^(M delta)log(e+eta) at infinity is finite uniformly for
M delta<=sigma/2. Consequently,

    |J_cov|<=C Upsilon kappa^sigma B_delta.           (BRC9)

For Shannon this holds without a density ceiling, a factor rank or
a logarithmic density factor. For CSP, if delta log M_den is bounded
on a declared density ceiling P<=M_den, then B_delta<=C B0.

## 4. The shared Euler defect is small on ALL marks

The common flux has the exact paired contribution

    J_common=(1/2) int int [
       A_X D_H(X,Y)+A_Y D_H(Y,X)
          +(A_X-A_Y)(Delta_X-Delta_Y)] nu dy,         (BRC10)

where X=(P0(y),P1(y)), Y=X(y+D0w), and
D_H(X,Y)=H(Y)+DH(Y).(X-Y)-H(X)>=0.
Let D_(D0,H) denote the current of the unit constant translation
generator, equivalently one half the integral of the two Bregman
gaps. The first two terms in BRC10 are at least ell D_(D0,H).

For the remaining term, differentiation of BRC3 gives

    |D Delta|<=C delta kappa P^r.                    (BRC11)

Indeed |k_delta'|U<=C delta: use
|u^delta-(1-u)^delta|<=delta |log(u/(1-u))|
and the boundedness of U|log(u/(1-u))|. Combine this with
|Du|<=C kappa U and |DlogP|<=C kappa.

For eta<=1, |delta_w A|<=C Upsilon eta and
|delta_w Delta|<=C delta eta P^r. For eta>=1 use
|delta_w A|<=Upsilon and
|delta_w Delta|<=delta log2(P(y)^r+P(y+D0w)^r).
After integration,

    |J_rad|<=C delta Upsilon kappa^sigma M_r.        (BRC12)

There is no inner mark cutoff, inverse cutoff power, or channel count.
Combining BRC9--12 proves the complete first-variation estimate

    J_q >=ell D_(D0,H)
             -C Upsilon h^(-1)B_delta
             -C delta Upsilon h^(-1)M_r.             (BRC13)

The last term is absent for Shannon. This is an inequality, not a
sign for the covariance current.

## 5. Exact physical/auxiliary consequence

Now use actual conservative original-bit forward laws with the
localization and moment hypotheses that justify FRA's flowed equation.
In particular this is not a live-label substitution: new live drift
and jump cross sources would have to be retained separately.

FRA's commutator gives, for each color,

    T P_i=L_(A_i^w-lambda/2,D0)^* P_i
                       +(lambda/4)(L_D1+L_D2)P_i.

The first observed coefficient is at least lambda/2.
Integrating the entropy transport term over full phase and using
BRC13 yields

    partial_t E_delta
       >=(lambda/2)D_(D0,H)
          +(lambda/4)(D_(D1,H)+D_(D2,H))
          -C h^(-1)B_delta-C delta h^(-1)M_r.        (BRC14)

Meanwhile the auxiliary convolution identity is exactly

    partial_h E_delta
          =a1 D_(D1,H)+a2 D_(D2,H),
    a1=lambda b1/4, a2=lambda/4.

All D terms are nonnegative by concavity. Thus, in distributional
time/scale form and then by the standard fixed-floor localization,

    partial_t E_delta
       >=partial_h E_delta
                       -C B_delta/h-C delta M_r/h.  (BRC15)

For Shannon no low-density regularization or Euler defect is needed
in the stated paired current. The actual-law temporal passage uses
the same true whole-phase cutoffs as FRA; it does not insert a
source-receiver symmetry.

For k copies conditional on one original bit, the jump system has
k block-axis families. BRC1--12 apply to each block with the SAME
translation power M and derivative constants; summing produces
C k times the two loss terms in BRC14--15. It does not create an
isotropic kd-dimensional Levy measure. No sublinear dependence on
the number of copies is asserted.

## 6. The exact rectangle and its unclosed numerical comparison

For a genuine rectangle 0<t<T and h0<h<H<=1, integrate BRC15:

    int_0^T [E_delta(t,H)-E_delta(t,h0)]dt
      <=int_(h0)^H [E_delta(T,h)-E_delta(0,h)]dh
        +C int_0^T int_(h0)^H B_delta(t,h) dh/h dt
        +C delta int_0^T int_(h0)^H M_r(t,h) dh/h dt. (BRC16)

For common-bit products the constants on the last two terms acquire k.
The sign and location of BOTH physical-time edges are retained.

KPF's original-law width estimates can bound the Brier double integral
on this rectangle, and a fixed-density CSP calibration with
delta log M_den bounded pays the last term by O(delta log(H/h0))
up to its explicit mass and density factors. A finite bound is not
automatically small compared with the coarse left face.

Following a characteristic t+h=constant instead produces a Brier
integral along that graph. KPF's fixed-time or dt-rectangle width
bound is not itself a bound on every such graph. This distinction
must survive any continuation.

For example the abstract scalar inequality E_t>=E_h-C E/h is
compatible with E=h^a for every 0<a<=C. Such a positive entropy
has an integrable logarithmic width and vanishes at the fine face.
Thus BRC15 and finite Brier width alone are not a proof of closure.

The next concrete obligation is a genuinely native quantitative
comparison of the accumulated Brier/covariance loss with the
coarse entropy and the two time edges, or an additional signed
cancellation. The all-mark estimate above removes prior rank and
log-width losses; it does not supply that comparison.

Sources reconstructed: SKR28 v2
d6d1362764f835a282ded962c6af64925e17fe31; CAC28 v1
9a0eec6bfb74193c7f775e928a6df3f89bf89950; FRA3.1--3.4 and its
actual-law localization; KPF28 v1
ce168742b3c4957b4f800b1abd6619c019708412.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
