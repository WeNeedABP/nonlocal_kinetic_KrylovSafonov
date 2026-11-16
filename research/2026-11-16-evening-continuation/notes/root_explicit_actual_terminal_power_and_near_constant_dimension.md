# Explicit actual terminal powers and near-constant dimension

Date: 2026-11-16 UTC. Author: /root. Identifier: TPD26, version 1.
Status: complete auxiliary candidate; separate audit requested.
The unrestricted target remains unresolved. PTC already proves an
all-contrast positive terminal power; this note gives a direct barrier,
a linear lower bound in the ellipticity ratio, and powers approaching
the ambient dimension as the contrast tends to one. The repository
already proves the complete target at sufficiently small contrast.
No new small-contrast target theorem is claimed.

## 1. Actual-law statement

Let 0<sigma<2, m>=1, and let Z be an existing finite cadlag
R^m-valued semimartingale with no continuous martingale part and zero
symmetric-truncation drift. Its actual predictable jump compensator is

    q_t(w)|w|^(-m-sigma) dw dt,
    q_t(w)=q_t(-w),  lambda<=q_t(w)<=Lambda.

The row can depend on the whole past. No Markov, density, coefficient
regularity, initial moment, or uniqueness assumption is imposed.
There are c=c(m,sigma)>0 and C=C(m,sigma)<infinity such that, with

    beta=c lambda/Lambda in (0,min(1,sigma)),

for every deterministic t>0 and r>0,

    sup_a P(|Z_t-a|<=r)
          <=min(1,C [r/(Lambda t)^(1/sigma)]^beta).       (TPD1)

Constants can be enlarged without changing beta. The same bound holds
conditionally after a stopping base time, for a fixed available elapsed
time, and for a center measurable at that base time. The proof below
actually retains an initial-distance weight.

A sharper near-constant statement is available. If

    a0(1-epsilon)<=q_t(w)<=a0(1+epsilon), 0<=epsilon<1,

there is a finite B=B(m,sigma) such that EVERY

    0<beta<=m-sigma B epsilon                            (TPD2)

is admissible, with Lambda t in TPD1 replaced by a0 t. In particular,
for each beta<m, the displayed estimate holds for a sufficiently small
positive relative contrast depending only on m,sigma,beta. At epsilon=0
one may take beta=m. The near-constant result has the stronger weight
(1+|Z_0-a|/(a0 t+r^sigma)^(1/sigma))^(-m-sigma).

A power below m does not assert a density. Singular terminal laws remain
compatible with both assertions.

## 2. A full-row Student barrier

Normalize time by Lambda, so the row interval is [rho,1], where
rho=lambda/Lambda. Set

    theta=min(sigma/8,1/8),
    F(y)=(1+|y|^2)^(-theta), r0=1/8.

We first prove two estimates, uniform over every even row k in [rho,1]:

    |L_k F(y)|<=C theta F(y),                             (TPD3)
    L_k F(y)<=-c0 rho theta F(y),  |y|<=r0.               (TPD4)

Here L_k=(1/2)int delta_w^2(.) k(w)|w|^(-m-sigma)dw.
The constants in TPD3--4 depend only on m,sigma.

For |w|<=1, the explicit Hessian of F and the comparability of
F(y+z) with F(y) for |z|<=1 give

    |delta_w^2 F(y)|<=C theta F(y)|w|^2.

For |w|>1, put R=(1+|y+w|^2)/(1+|y|^2). The elementary bounds

    [2(1+|w|^2)]^(-1)<=R<=2(1+|w|^2)

and the mean value formula for R^(-theta) imply

    |F(y+w)/F(y)-1|
       <=C theta log(2+|w|)(1+|w|)^(2theta).

The same bound holds at -w. Since 2theta<=sigma/4, its full large-mark
integral is finite, with a constant independent of rho. Together these
bounds prove TPD3. No mark cutoff or first moment of the Levy tail is
used.

For TPD4, F is concave on the ball |y|<=3r0: its radial Hessian
eigenvalue has the sign of (2theta+1)|y|^2-1. If |y|<=r0 and
|w|<=2r0, the segment from y-w to y+w remains in that concavity ball,
so delta_w^2 F(y)<=0. If |w|>2r0, both |y+w| and |y-w| are at least
|y|, and the same inequality follows from radial decrease. On the
fixed annulus 1<|w|<2, moreover,

    F(y)-F(y+w)
       >=(1+r0^2)^(-theta)-(1+(1-r0)^2)^(-theta)
       >=c1 theta.

The last positive constant is uniform for the displayed fixed theta
(and can also be chosen uniformly for 0<theta<=1/8). Thus every paired
increment is nonpositive and the annulus contributes a strictly
negative amount at least c0 rho theta. Since F<=1, TPD4 follows.

Choose a fixed R>=1, depending only on m,sigma, so large that

    C R^(-sigma)<=d0/2,
    d0=(2/sigma)r0^2/(1+r0^2).

Choose a fixed c2>0 small enough that

    c2<=min(c0 R^(-sigma)/2,d0/4)

and also sigma theta c2<min(1,sigma). Set beta=sigma theta c2 rho.
For every y, the rescaled self-similar operator has the strict sign

    -beta F/sigma -(y.grad F)/sigma-R^(-sigma)L_k F>=0.  (TPD5)

Indeed, inside r0 use TPD4 and -y.grad F>=0. Outside r0, the middle
term is at least theta d0 F, whereas the last term costs at most
C theta R^(-sigma)F and beta/sigma<=theta d0/4. The rows that occur
after rescaling w remain even and in [rho,1], so this is a pointwise
inequality for every actual row, not for an averaged coefficient.

For a target radius r>0 define

    W_r(s,y)=C0 r^beta (s+r^sigma)^(-beta/sigma)
             F(y/[R(s+r^sigma)^(1/sigma)]).

Choose C0 so that C0 F(1/R)>=1. Then W_r(0,y)>=1 on |y|<=r.
The chain rule and TPD5 give

    partial_s W_r-L_k W_r>=0                            (TPD6)

for every admissible row. The full tail integral is legitimate by
TPD3; all spatial derivatives are bounded on each fixed r>0 time
interval. Also 0<=W_r<=C0.

Apply the actual jump formula to W_r(t-s,Z_s-a). Its predictable
drift is nonpositive by TPD6. Localization and bounded convergence
(or the bounded-test compensated formula directly) give

    P(|Z_t-a|<=r)
       <=E W_r(t,Z_0-a)
       <=C0 [r/(t+r^sigma)^(1/sigma)]^beta.             (TPD7)

The full initial-distance factor F can be retained inside the first
expectation. Rescaling t back to Lambda t proves TPD1. Conditional
versions follow from the same bounded supermartingale argument; no
new process is constructed after conditioning.

## 3. A sharper stable-density barrier near constant contrast

Let p_s be the exact isotropic density of exp(s L_0), where

    L_0=(1/2)int delta_w^2(.) |w|^(-m-sigma)dw.

The inherited SVS1--13 prove, by positive Gaussian subordination,
positivity, scaling, and

    c(1+|y|)^(-m-sigma)<=p_1(y)<=C(1+|y|)^(-m-sigma),
    |D^2p_1(y)|<=C min(1,|y|^(-m-sigma-2)).

We use the exact source and its matching audit listed below. These
bounds imply the additional absolute-curvature estimate

    J_s(y):=(1/2)int |delta_w^2 p_s(y)| |w|^(-m-sigma)dw
                         <=B s^(-1)p_s(y).            (TPD8)

Here is a direct check. It suffices to take s=1. On |y|<=2, the
bounded Hessian controls marks |w|<=1, and boundedness controls their
complement; p_1 has a positive minimum on this ball. For |y|>2 split
at |w|=|y|/2. On the inner part the far Hessian bound yields

    C |y|^(-m-sigma-2) int_(|w|<=|y|/2)|w|^(2-m-sigma)dw
                        <=C |y|^(-m-2sigma).

On the outer part, each incoming density integrates to at most one
against a weight bounded by C|y|^(-m-sigma), and the outgoing density
costs at most C p_1(y)|y|^(-sigma). The lower bound for p_1 proves
TPD8 at age one. Stable scaling proves it for every s>0. All marks,
including the large incoming term, are retained.

Normalize a0=1 by time. For any 0<beta<=m satisfying TPD2, set

    V_r(s,y)=C3 r^beta (s+r^sigma)^((m-beta)/sigma)
                          p_(s+r^sigma)(y).

Since r^m p_(r^sigma)(y)=p_1(y/r), choose C3 so that
V_r(0,y)>=1 on |y|<=r. For an actual row q=1+e with |e|<=epsilon,

    partial_s V_r-L_q V_r
      >=[(m-beta)/sigma-epsilon B] V_r/(s+r^sigma)>=0.  (TPD9)

The first term uses partial_s p_s=L_0p_s, and the perturbation is
bounded by epsilon J_s. The row e is kept frozen at the actual
sender; its sign and its radial/angular dependence are arbitrary.
The same actual supermartingale argument as in Section 2 proves

    P(|Z_t-a|<=r)
      <=C E{[r/(a0 t+r^sigma)^(1/sigma)]^beta
          [1+|Z_0-a|/(a0 t+r^sigma)^(1/sigma)]^(-m-sigma)}. (TPD10)

The constant is independent of the row and of r,t. This gives TPD2
without an entropy-to-small-ball recursion. In particular the error
in the exponent is linear in the relative contrast, not a logarithmic
bound on the mass of one small ball.

## 4. Exact terminal kinetic projections

Let an actual kinetic law in dimension d satisfy X'=V and the
original increment-even row bounds. Fix a terminal horizon t and put

    Y_s=X_s+(t-s)V_s, 0<=s<=t.

Transport cancels exactly, and every jump of V of size w gives a
jump (t-s)w of Y. Its compensator is an even d-dimensional stable
row with the same ellipticity ratio and deterministic amplitude
(t-s)^sigma. Under the clock

    A_t=int_0^t (t-s)^sigma ds=t^(1+sigma)/(1+sigma),

Y is a semimartingale of the class in Section 1, and Y_t=X_t. The
single vanishing endpoint of this clock causes no added drift. Thus

    sup_a P(|X_t-a|<=r)
       <=min(1,C [r/(Lambda A_t)^(1/sigma)]^beta),       (TPD11)

where beta=c(d,sigma)lambda/Lambda. Under a near-constant row,
any beta<=d-sigma B(d,sigma)epsilon is available instead. The weighted
version retains the initial ballistic center X_0+tV_0.

More generally, for scalar a dot X_t+b dot V_t use the exact PTC
clock int_0^t |b+(t-s)a|^sigma ds. Integration over orthogonal mark
hyperplanes multiplies both scalar ellipticity endpoints by the same
positive constant, preserving the relative contrast. Sections 1--3
then apply in dimension one. Stopping-base conditional versions are
proved with the same fixed remaining horizon, not by anticipating a
future stopping endpoint.

For the one-dimensional native parent, the near-constant consequence
can pay the numerical premise

    beta>sigma/(1+sigma)

of DPF's product/reference trace: choose epsilon so that
sigma B(1,sigma)epsilon<1/(1+sigma). Any fixed positive parent age
buffer gives the required spatial Frostman constant. A finite mixture
with uniformly bounded masses preserves this bound. A natural law
already dominated by a fixed constant times its original cohort law
inherits the same unconditional estimate. No unproved uniform bound
on a conditional ground-state density is being inserted.

The conclusion of DPF at this interface is still a constant-reference
trace estimate, not a transfer to the full actual evolved cross source.
The complete small-contrast target is already proved by SH/SCH; the
calculation here serves as a quantitative calibration of this newer
trace approach and an explicit all-contrast concentration refinement.

## 5. Provenance and remaining limitations

- PTC, research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca: read completely.
  It already proves a positive all-contrast actual power and the exact
  focal/time-change argument. This note does not claim that theorem
  as new. The changes are the direct barriers and their exponent bounds.
- SVS, research/2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md,
  blob 9dce9829c633bccbe2fe62fb62fa0976eafd9fa4, and its complete audit
  root_audit_exact_stable_velocity_smoothing.md, blob
  0478ad626db295076017c92cd858bc13bb349dac: both read completely.
  Only the constant isotropic kernel estimates in SVS1--13 are used.
- SH, research/legacy-root/notes/undated/small_contrast_holder.md,
  current blob 7aef75dccbcd68275be69ba320bcf6bf25f04c4b, read completely;
  SCH, research/2026-10-28-continuation/coupling_small_contrast_exact_holder.md,
  blob 0f53e5ae1f3c7eb9cde60b778873d485fc5065d1, read completely.
  These already establish the complete small-contrast target. They are
  credited here, not used as premises in TPD1--11.
- DPF, notes/native_product_forcing_kinetic_duhamel_projection_gain.md,
  blob 1edf8332b697796585f76f4aadda2016e786e186; matching audit
  audits/root_audit_product_forcing_and_weighted_reference_gain.md,
  blob c42aefe13013cbefe6bcc94fb63feace384f44ff. Only its previously reviewed strict
  threshold beta>sigma/(1+sigma) is cited as a potential application;
  TPD's proof is independent of DPF.

The endpoint law may be singular even though its ball masses have a
power upper bound. Neither the new explicit all-contrast power nor its
near-constant sharpening proves a full spatial occupation density,
a common overlap measure, or the unrestricted Holder estimate. The
actual source/current obligation remains unchanged.
