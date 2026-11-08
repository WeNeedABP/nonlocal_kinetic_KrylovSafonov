# Finite-height spatial coverage for the full affine-tilt class

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: AFC. Status: **WRITTEN PROPER-CLASS FINITE-LOCUS THEOREM; independent audit requested.**

The exact unrestricted target remains unresolved. Unlike the earlier PAV endpoint theorem, this argument uses no proximal convexity, smooth winning graph, Brownian endpoint regularity or control energy. It propagates bounded ORIGINAL profile values through a spatial interval using the two-sided source and the x-independent velocity curvature of the specified class.

## 1. Precise assumptions and conclusion

Fix 1<sigma<2, lambda<=Lambda, T>0, receiver radius r>0, and a spatial interval J containing [x_0-ell,x_0+ell] in its interior, where ell>0. Let a classical profile be nonnegative on its entire receiving domain and have the exact form

    h(t,x,v)=A(t,x)+Phi(t,v)-a(t,x)v.                   (AFC1)

The original row is measurable, increment-even, and satisfies the full stable bounds. All original principal values and large receiving tails exist. A sufficient tail assumption is |Phi(t,v)|<=C(1+|v|)^beta with beta<sigma; the affine velocity tail is integrable because sigma>1.

On (0,T) x J x an open velocity interval containing [-r,r], assume

    |(partial_t+v partial_x+L_k)h|<=S almost everywhere. (AFC2)

For t in [0,T] and v in [-r,r], suppose

    |Phi_t(t,v)|<=M_t,
    Q_sigma Phi(t,v)
      :=int_R |delta_w^2 Phi(t,v)| |w|^(-1-sigma)dw
      <=M_2.                                          (AFC3)

Every receiving velocity is included in Q_sigma; it is not a truncated bound. This is an off-contact bound at all displayed receiver sources, not merely an average along a selected trajectory.

At the ONE initial physical fiber, assume the actual receiving mean

    (1/(2r)) int_(-r)^r h(0,x_0,v)dv <= H_0.            (AFC4)

Then there is an explicit finite constant H_* depending only on

    sigma,Lambda,T,r,ell,S,M_t,M_2,H_0

and a fixed harmless mollifier constant, such that

    0<=h(t,x,v)<=H_*
    for 0<=t<=T, |x-x_0|<=ell, |v|<=r.                (AFC5)

No lower bound on the Hessian of h or of a proximal objective is required. No bound on a_t is assumed or concluded. In particular arbitrary nonconvex velocity potentials and center shocks are allowed, subject to AFC3.

The source estimate is essential, and the proof below never evaluates an exceptional measurable source at a prescribed path or receiver section.

## 2. Normalize the velocity potential using its actual curvature

Choose once an even, smooth, compactly supported probability mollifier eta, and put eta_r(w)=r^(-1)eta(w/r), with support in (-r,r). At each fixed t,

    Phi_r(t,v)=int eta_r(w)Phi(t,v+w)dw.

Evenness gives

    Phi_r(t,v)-Phi(t,v)
       =(1/2)int eta_r(w)delta_w^2 Phi(t,v)dw.

Since eta_r(w)<=C_eta r^sigma |w|^(-1-sigma), AFC3 implies

    |Phi_r(t,v)-Phi(t,v)|<=C_eta M_2 r^sigma.           (AFC6)

Similarly, integration by parts and the vanishing zeroth and first moments of eta_r'' give

    (Phi_r)_(vv)(t,v)
       =(1/2)int eta_r''(w)delta_w^2 Phi(t,v)dw,
    |(Phi_r)_(vv)(t,v)|<=C_eta M_2 r^(sigma-2).         (AFC7)

These estimates use the full receiving values of Phi, even when v+w leaves the displayed source interval. The base velocity v remains in [-r,r], where AFC3 is assumed.

At time zero subtract the single affine function

    c_0+c_1 v=Phi_r(0,0)+(Phi_r)_v(0,0)v

from Phi, and absorb it into A and a:

    Phi_tilde=Phi-c_0-c_1 v,
    A_tilde=A+c_0,       a_tilde=a-c_1.                 (AFC8)

This changes neither h nor any of A_t,a_x,A_x-a_t. It changes neither Phi_t nor its second differences. The full original generator of the subtracted affine function is zero in the present sigma>1 setting. Hence every assumption is preserved.

Taylor's theorem for Phi_r(0,.) and AFC6--7 give

    sup_(|v|<=r)|Phi_tilde(0,v)|<=M_0,
    M_0=C_eta' M_2 r^sigma.                            (AFC9)

Here C_eta' absorbs the two mollification errors and the Taylor remainder. Since the affine subtraction is TIME INDEPENDENT, the given Phi_t bound then yields

    sup_(0<=t<=T, |v|<=r)|Phi_tilde(t,v)|<=M,
    M=M_0+M_t T.                                      (AFC10)

For the remainder of the proof rename the normalized functions A,a,Phi. These are merely coordinates for the same original profile.

The symmetric mean in AFC4 cancels the velocity-linear term. Therefore

    A(0,x_0)<=H_0+M_0=:A_0.                           (AFC11)

Nonnegativity of h at v=0 also gives A(t,x)>=-M throughout the spatial source interval.

## 3. The source controls three coefficients, not just the spatial tilt

The full affine generator cancellation gives

    G:=(T+L_k)h
      =A_t+v(A_x-a_t)-a_x v^2+B(t,x,v),
    B=Phi_t+L_k Phi,
    |B|<=B_*:=M_t+(Lambda/2)M_2.                       (AFC12)

Set

    F=S+B_*,       E=F/r,       K=2F/r^2.

For almost every (t,x), Fubini and AFC2 imply that the quadratic polynomial

    P(v)=A_t+v(A_x-a_t)-a_x v^2

is bounded in absolute value by F for almost every v in the source interval. Polynomial continuity extends this bound to every velocity in that interval. Evaluating this continuous polynomial at 0 and +/-r now gives

    |A_t|<=F,
    |A_x-a_t|<=E,
    |a_x|<=K.                                         (AFC13)

Smoothness of the displayed coefficients extends these inequalities from almost every (t,x) to the interior. This is the same legitimate essential-source step as PAV; no measurable source or collision value was assigned at an exceptional receiver.

Write e=A_x-a_t, so |e|<=E. Notice that AFC13 does not bound A_x and a_t separately. The following time-average identity retains their cancellation.

## 4. Positivity controls the unknown time-average slope

Define

    bar A(x)=(1/T)int_0^T A(t,x)dt,
    H(x)=a(T,x)-a(0,x),
    bar e(x)=(1/T)int_0^T e(t,x)dt.

The exact relation A_x=a_t+e gives

    (bar A)'(x)=H(x)/T+bar e(x),
    |bar e|<=E,       |H(x)-H(y)|<=2K|x-y|.            (AFC14)

Also

    bar A(x)>=-M,
    bar A(x_0)<=A_0+FT.                               (AFC15)

Let m=H(x_0)/T. Integrating AFC14 from x_0 to x gives

    bar A(x)=bar A(x_0)+m(x-x_0)+R(x),
    |R(x)|<=K|x-x_0|^2/T+E|x-x_0|.                   (AFC16)

Use the lower bound bar A>=-M at BOTH x_0+ell and x_0-ell. It follows that

    |m| <=[bar A(x_0)+M]/ell+K ell/T+E.                (AFC17)

Thus the undetermined common time slope a_t cannot create an arbitrarily steep spatial affine part while the original nonnegative profile stays finite at x_0. This is the step where positivity on a spatial neighborhood, rather than only along one selected path, is used.

For |x-x_0|<=ell, AFC16--17 imply

    bar A(x)
      <=2 bar A(x_0)+M+2K ell^2/T+2E ell.

The first estimate in AFC13 gives |A(t,x)-bar A(x)|<=FT. Therefore

    A(t,x)<=A_*:=2A_0+3FT+M+2K ell^2/T+2E ell.         (AFC18)

All constants are explicit and independent of any profile index. The factor ell^2/T is retained; no zero-time or long-range uniformity is claimed.

## 5. Recover the tilt and the original profile values

At the fixed receivers +/-r, nonnegativity gives

    0<=A+Phi(t,r)-ar,
    0<=A+Phi(t,-r)+ar.

Together with AFC10 and AFC18 these imply

    |a(t,x)| <=(A_*+M)/r.                             (AFC19)

Finally, for |v|<=r,

    h=A+Phi-av
      <=A_*+M+|a|r <=2(A_*+M)=:H_*.                  (AFC20)

This proves AFC5. The calculation bounds the original h, not a separately constructed envelope or a value at a nearby fiber. Every step is deterministic and applies before any native limit.

## 6. Actual minimum seeds and paired finite-locus overlap

The receiving mean AFC4 can be supplied by the existing actual minimum seed. If h(0,x_0,v_0)=m, |v_0|+m<=M_min, h>=m and

    int_(|u-v_0|<=R_rec)
       [h(0,x_0,u)-m]|u-v_0|^(-1-sigma)du<=S_min,

then, for R_rec>=r+M_min,

    int_(-r)^r h(0,x_0,u)du
       <=2rm+(r+M_min)^(1+sigma)S_min.                (AFC21)

This is the actual receiving estimate at the same physical fiber, in the fixed-radius-before-native-index order. It does not assume a pointwise bound at a selected receiver. It is the symmetric-interval version of CEC's averaged initialization.

For two native colors satisfying AFC1--4 with common uniform data, take source intervals large enough that their AFC5 spatial coverage regions overlap. The theorem gives uniform finite values of both ORIGINAL profiles at the same time, position and every receiver in [-r,r]. Their exact complementary sum

    h_0+h_1=alpha^(-1)+2K_native Q,       Q>=0

then contradicts alpha tending to zero. This is a completed finite-locus contradiction for this specified proper class, without an endpoint-map theorem and without a smooth-winner premise.

It is not a proof for the original unrestricted target. Arbitrary native profiles do not have x-independent velocity curvature, and the current native budgets do not provide AFC3 at every off-contact receiver. A source bound for h alone is not a bound for Phi_t or for Q_sigma Phi. Those assumptions remain visible in the statement.

## 7. Exact comparison with the current research notes

- PAV: `paired_source_affine_velocity_tilt_endpoint_repair.md`, blob `86a08b187f0d921c0e2dbbc0f17531ef42c60470`. AFC retains its full-affine source assumptions but uses all three polynomial coefficients and positivity to bypass proximal geometry.
- SCJ: `scalar_ordered_fan_source_compatible_jump.md`, blob `6e9ca1a9dc27392d243974101444270f4430c4d1`. SCJ violates AFC2's lower-source bound, so its endpoint jump does not contradict AFC.
- CEC: `scalar_actual_center_controls_and_variation.md`, source version `197fb773018e70af70517f0f6131c9dc064deea5`, Section 2, supplies the actual averaged minimum-seed interface used in AFC21.
- The general fixed-velocity commutator is OC14 in `reselection_optimal_common_flight_cost.md`, blob `b61e534c8fc9aa1c0be075c0771adaaf31e218bf`. In a general profile its x-dependent velocity curvature adds a characteristic derivative that AFC's polynomial reduction does not contain.

The next unrestricted test is to replace that x-independent-curvature cancellation by a paid spacetime receiver identity. No such replacement is asserted here. No historical source or shared navigation file was modified.
