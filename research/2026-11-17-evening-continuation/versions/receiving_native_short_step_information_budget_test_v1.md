# Native short-step information loss is not linear in the bit budget

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **NAC28**, version 1.
Status: proved finite-time native-information calibration for sigma=1.
It tests a proposed composition of acceptance losses using only native
bit fidelity, martingale bracket, or a zero drift budget. The original
fixed-macroscopic-window target remains open.

Unlike a snapshot Hessian test, the construction uses one actual common
smooth full-stable kinetic law throughout each declared interval,
one unchanged original bit, and a genuine bounded native martingale.
Every receiving state is retained. The interval length tends to zero;
no conclusion about a fixed macroscopic interval is asserted.

## 1. Precise conclusion

There are fixed constants c,C,h_*>0, one fixed compact original-color
initial population, one fixed smooth common scalar Cauchy row, and one
fixed positive phase observation kernel, such that for every
0<h<h_* the following hold.

Let I be the unchanged balanced original bit. The same actual phase
process Z_t=(X_t,V_t) is used on [0,h]. There is a bounded deterministic
Markov conditional-expectation field F_h(t,z) in [0,1] such that
F_t=F_h(t,Z_t) is a martingale and

    sup_(0<=t<=h) E|F_t-I| <= C h^2,
    E [F]_h <= C h^2,
    E sup_(0<=t<=h)|F_t-I|^2 <= C h^2.              (NAC1)

The expected predictable bracket has the same bound. There is no
finite-variation drift. If a bit-change event is defined by leaving
distance 1/2 from I, its probability is also O(h^2).

Nevertheless, for the SAME fixed phase observer Y_t, the original-bit
conditional entropy satisfies

    H(I|Y_0)-H(I|Y_h) >= c h.                       (NAC2)

Thus no estimate of the form

    observation entropy debit <= C_* epsilon^beta

can hold uniformly over these short steps using only the native budget
epsilon in NAC1 when beta>1/2. In particular a linear native-bit or
bracket payment is false. A square-root payment is not excluded.

The construction does not satisfy every additional native input used
elsewhere: no small absolute paired-curvature/transport budget of the
SAC type is proved here, and no fixed-length future strip with the same
small fidelity parameter is supplied.

## 2. A fixed compact experiment with negative full entropy derivative

Use the complete Cauchy generator L from CCG28:

    Fourier(Lf)(xi)=-|xi| Fourier(f)(xi),
    f_s(v)=s/[pi(s^2+v^2)],
    L f_s=partial_s f_s.

Fix A0=a-c, A1=a+c with a>c>0. Choose one fixed epsilon0>0
small enough that CCG28's k=1 derivative bound applies and

    c-a epsilon0>0.

For the untruncated velocity priors

    nu_i=f_(1/2+sigma_i epsilon0)(v)dv,
    sigma_0=-1, sigma_1=1,

and velocity observation kernel K=f_(1/2), the observed color
densities are f_(1+sigma_i epsilon0). CCG3--4 give the strictly
negative physical velocity entropy derivative

    sum_i int beta_i A_i L P_i =-d0<0.              (NAC3)

Here P_i includes its original mass 1/2 and beta_i=log(P/P_i).

Now truncate BOTH velocity priors to [-R,R] and normalize each,
using one fixed sufficiently large R. The prior density ratio
is bounded above and below uniformly in R, because the two
Cauchy scales are fixed. Positive convolution preserves those
bounds. Also

    |L K|<=2K.

Consequently the binary gradients are uniformly bounded, the
observed densities and their velocity generators converge in L1
as R tends to infinity, and NAC3 remains strictly negative for
some fixed finite R. Fix this R permanently. Write these compact
symmetric priors as nu_i^R.

Put the two initial positions at x_0=-1 and x_1=1. Let the spatial
observation kernel be a broad fixed Cauchy density G=f_M with M
sufficiently large. The full phase observer is the SAME product
kernel

    K_phase(x,v)=G(x)K(v).                          (NAC4)

At time zero its actual colored densities are

    P_i^0(x,v)=(1/2)G(x-x_i)(K*nu_i^R)(v).

The ratio G(x+1)/G(x-1) tends to one uniformly in x as M tends
to infinity. Therefore the full velocity entropy current tends
to NAC3 as M grows. Fix M so that it is at most -d0/2.

The transport part is EXACTLY zero at this initial population.
Its density flux is

    -(1/2) partial_x G(x-x_i)
                       [K*(v nu_i^R)](v).

The bracketed function is odd in v, while both P_i^0 and their
binary gradients are even in v. Its integral against beta_i
therefore vanishes. Thus the complete kinetic observed entropy
has a strictly negative initial current

    J_0<=-d0/2.                                    (NAC5)

All source priors are now fixed and compact. The posterior
P_i^0/(P_0^0+P_1^0) is bounded away from zero and one uniformly
in (x,v): the spatial translated Cauchy ratios and the smoothed
velocity prior ratios are both bounded. In particular the initial
conditional entropy is a fixed positive number.

## 3. The actual common row and its short-time coupling

Choose one smooth globally bounded Lipschitz function a(x) with

    a(x)=A_i for |x-x_i|<=1/4,
    A0<=a(x)<=A1.

The actual common row is

    q(x,v,w)=a(x).                                  (NAC6)

It is increment-even and has a rank-one Hilbert factorization
with fixed norm. Define the full kinetic process by

    dX_t=V_t dt,        dV_t=a(X_t)dL_t,

using one symmetric Cauchy process. Smooth bounded Lipschitz
coefficients give the usual compensated-small-jump construction;
the finitely many large jumps are inserted successively.
Cauchy scaling gives exactly the multiplier a(X_t) in NAC6.

Conditional on I=i, start from X_0=x_i and V_0 distributed as
the fixed compact nu_i^R. The process is never stopped or reset.
Couple it with the constant-rate reference

    Vbar_t=V_0+A_i L_t,
    Xbar_t=x_i+t V_0+A_i int_0^t L_s ds

until the first actual exit from the spatial plateau.

For h small enough that hR<=1/8, plateau exit before h implies

    sup_(s<=h)|L_s|>=c/h.

The elementary stable maximal-tail estimate gives

    Pr(plateau exit before h | I=i)<=C h^2.         (NAC7)

For completeness, split marks at size c/(2h). The probability of
one larger mark is O(h^2). The remaining compensated martingale
has quadratic variation O(h*(1/h))=O(1); Doob's inequality at
threshold c/h is again O(h^2). Symmetry removes a truncation drift.

Thus the actual and constant-rate joint phase laws at time h
have total variation distance O(h^2). This is a coupling of the
actual common row, not a permanent replacement by color-dependent
rows. All trajectories after a plateau exit remain in the actual law.

## 4. The finite entropy debit is a genuine nonlinear statement

This section justifies NAC2 for the complete nonlinear entropy,
rather than only its first-variation pairing.

For the constant-rate reference, let L_r denote the stable
translation generator in direction (r,1), and let L_0 act only
in v. On the fixed product kernel G(x)K(v), for 0<|r|<=1/2,

    ||(L_r-L_0)(G K)||_1
                         <=C |r| log(e/|r|).         (NAC8)

To check this, expand the paired translation difference as

    (1/2) delta_(rw)^2 G(x) K(v)
      +(1/2)[G(x+rw)-G(x)][K(v+w)-K(v)]
      +(1/2)[G(x-rw)-G(x)][K(v-w)-K(v)].

Its L1 norm is bounded by

    C min(r^2 w^2,1)
        +C min(|rw|,1)min(|w|,1).

Integrating against |w|^(-2)dw and splitting at |w|=1 and
|w|=1/|r| proves NAC8.

The reference kinetic noise has convolution exponent
A_i int_0^h L_r dr. All these translation generators commute.
Interpolate its exponent with A_i h L_0; each interpolation is
still a probability convolution. Contractivity in L1 and NAC8
show that the difference on the fixed kernel is

    O(h^2 log(e/h))=o(h).                            (NAC9)

The deterministic initial ballistic shift x_i+hV_0 has the
usual first L1 derivative because |V_0|<=R. The vertical
Cauchy semigroup is L1 differentiable on K, with derivative LK.
Consequently the observed reference densities have the complete
L1 expansion

    P_i^ref(h)=P_i^0+h G_i+o_L1(h),                 (NAC10)

where G_i is the sum of the transport and velocity fluxes used
in NAC5. By NAC7, the actual observed densities have the SAME
L1 expansion.

The binary entropy functional is differentiable along this
expansion because the BASE posterior is uniformly interior.
A useful elementary justification is the following. If a positive
vector X has both color fractions at least eta>0, then for every
Y in the nonnegative quadrant,

    |H(Y)-H(X)|<=C_eta |Y-X|_1.                     (NAC11)

If |Y-X|_1 is small compared with eta|X|_1, the full segment has
interior color fractions and bounded entropy gradients. Otherwise
H(X)+H(Y)<=log2(|X|_1+|Y|_1)<=C_eta|Y-X|_1.
This proves NAC11 globally.

Apply pointwise differentiability, NAC11, and uniform integrability
of (P(h)-P^0)/h, which follows from L1 convergence in NAC10.
The integrated nonlinear entropy derivative is exactly
sum_i int beta_i G_i=J_0. Thus

    H(I|Y_h)=H(I|Y_0)+h J_0+o(h),

and NAC2 follows for all sufficiently small h.

This argument avoids an unproved interchange involving separately
infinite tail derivatives. The actual nonlinear right derivative
and the finite entropy debit are established.

## 5. A genuine native full-path martingale with a small budget

Choose one fixed smooth g:R->[0,1], equal to zero near the
entire left plateau and to one near the entire right plateau.
Let

    J_h=g(X_h),
    F_t=E[J_h | F_t^phase],       0<=t<=h.           (NAC12)

The original bit I is part of the initial sigma-field.
The Markov property gives a deterministic conditional-expectation
field F_h(t,z) with F_t=F_h(t,Z_t). No separate evolution or
new label normalization is chosen.

If the path remains in its initial plateau, J_h=I. Hence NAC7
gives

    E|J_h-I|<=C h^2,
    E|J_h-I|^2<=C h^2.                              (NAC13)

Conditional Jensen yields E|F_t-I|<=E|J_h-I| for every t.
Since F is a bounded martingale,

    E[F]_h=E|J_h-F_0|^2
          <=E|J_h-I|^2<=C h^2.                     (NAC14)

The same identity holds for the predictable bracket.
Finally F_t-I is a martingale, so Doob's L2 inequality gives
the maximal bound in NAC1. The mean intrinsic fold
E min(F_t,1-F_t) is also at most E|F_t-I|.

All jumps, overshoots, and true receiving states occur in this
same full process. There is no killing, no reset, no compensator
discard, and no future independent refit. The native finite-
variation drift is exactly zero.

The argument only uses the deterministic Markov conditional-
expectation field and its martingale identity. It does not need
to assert a new global classical regularity theorem for this field.

## 6. What the example does and does not settle

For this family epsilon_h<=C h^2, whereas the entropy debit is
at least c h. Thus any uniform payment C_* epsilon_h^beta with
beta>1/2 fails, including a linear payment by bit changes or
quadratic variation. Information can be transferred from a
hidden phase tag into the observed velocity distribution while
the tag itself is almost unchanged.

The additional positive channels are not illegal color-specific
laws: NAC6 is one common smooth rank-one row. The constant-rate
colored laws are used only as coupled short-time references,
with their exact O(h^2) error retained.

The example leaves open several mechanisms that could still
solve the research gate:

- a square-root or weaker native payment;
- a bound using SAC's separate absolute transport/paired-curvature
  budget, which is not supplied here;
- a finite-time estimate using a fixed macroscopic interval and
  the full geometric spread, rather than a uniform local step;
- a current tied to the exact two-oblique FRA observation family
  and retaining additional geometric boundary terms.

The field and terminal target in NAC12 depend on the declared
short interval h. They may not be silently restarted on consecutive
steps and then called one fixed macroscopic native solution.
No such composition or counterexample is claimed.

## 7. Provenance and next action

The negative Cauchy scale current is CCG28 v2,
receiving_common_bit_coarse_cauchy_current_growth.md,
blob 7e1c62c83e49b224a09321ee9e75b60f516fa8b4.
Its independent material audit is
bdc521ce73b99c309472486912143957fb96be63.

All compact truncation, common-row coupling, full kinetic
derivative, and native martingale arguments are written above.

Next action: attempt a genuinely macroscopic or square-root
native information payment, retaining the exact original field
over the whole interval. A linear per-acceptance bit-budget
estimate is not a valid shortcut.
