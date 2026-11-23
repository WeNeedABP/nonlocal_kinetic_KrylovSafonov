# A joint power Bregman identity and the capped-copy frequency balance

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PJB37**.
Status: exact finite joint/copy identities and a proved quadratic periodic
calibration. A nonlinear same-prior comparison and the actual RTO average
remain open.

## 1. The unweighted intrinsic-floor problem

Use RFL37,
`potential_unweighted_base_intrinsic_floor_and_actual_law.md`, exact
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, with audit
`499dd302c3f638b0bd07a35ee587777856ead0ec`, and its PNS/MPB ancestry.
All its same-law source, full receiving, and raw-optimization restrictions
remain in force. This note isolates one constant-row physical floor;
the residual rough row is not declared constant or discarded.

Fix c>=1, 0<p<=1/4, k=c/p, and e>0. For one colored slot define

    alpha=(k-1)p/(1-p)=(c-p)/(1-p)>=1,
    ell_e(u,v)=p(u^k+e)v^(1-k)+(1-p)v^alpha-e^p,
    v>0, u>=0.                                            (B1)

The variable v in B1 is a decision, not physical velocity. The formula
also has its ordinary positive-slot e=0 limit. For every x>=0,

    (x+e)^p-e^p
      =inf_(v>0)[p(x+e)v^(1-k)+(1-p)v^alpha-e^p],
    v_*=(x+e)^((1-p)/(k-1)).                              (B2)

Indeed the derivative vanishes precisely when
`v^(k+alpha-1)=x+e`, and both summands are convex in v. The minimizing
value follows from `alpha=(k-1)p/(1-p)`.

For the actual Gaussian posterior x=a/P, B2 is RFL's entropy decision.
The two colors are minimized independently and then added. With the
intrinsic choice e=exp(-L_0/p), the scaled decision lies in

    exp[-L_0(1-p)/(c-p)] <= v_*
                           <= (1+e)^((1-p)/(k-1)).             (B3)

Thus its range is bounded above and away from zero independently of p
at fixed c,L_0. This does not make every finite power of its ratio
uniform: the exponent k still diverges.

## 2. Exact joint convexity and finite Bregman decomposition

Write

    h_e(v)=p e v^(1-k)+(1-p)v^alpha.

The map `u^k v^(1-k)=v(u/v)^k` is a convex perspective. Both terms in
h_e are convex. Hence ell_e is jointly convex in (u,v). For
`B_k(a',a)=a'^k-a^k-k a^(k-1)(a'-a)`, its exact finite Bregman is

    D_ell((u',v'),(u,v))
      =p v' B_k(u'/v',u/v)+D_h(v',v),                 (B4)
    D_h(v',v)=h_e(v')-h_e(v)-h_e'(v)(v'-v).

Both terms are nonnegative. The first vanishes exactly on the
perspective ray `u'/u=v'/v` when u>0. The true receiver cap u'<=1
can prevent that ray from being available; it has not been removed
from the actual identity.

At the output optimum, conditional integration of `partial_v ell_e`
is zero. If a constant physical row a_0 is split from the original q,
the source-completed contribution of that floor is exactly

    a_0 int mu(dz)K(y-z)dy int nu(dw)
         D_ell((u(z+Lw),v(y+Lw)),(u(z),v(y))).        (B5)

The original source coefficient `partial_u ell_e` and scalar source
debit are kept separately. To check B5, shift the receiving output so
that its Gaussian kernel is again K(y-z), subtract the linear height
increment, and then subtract the linear decision increment. The latter
integrates to zero because a_0 is constant and the old output decision
satisfies its Euler equation. No such cancellation is asserted for the
remaining source-dependent row q-a_0.

## 3. The literal finite copy is a different Bregman

Let K_s=K*G_s, where G_s is the actual Gaussian variance increment in
the physical L directions, and let v_s be the new output optimizer.
Then the complete finite-copy gain for this slot is

    N_e(K_s)-N_e(K)
      =int mu(dz)K(y-z)dy int G_s(dh)
         D_ell((u(z),v_s(y+h)),(u(z),v(y))).          (B6)

This follows directly from the variational values and the same old
Euler cancellation. In B6 the height is frozen, whereas B5 uses its
true receiving value. Formula B6 already includes the change of
decision and counts it once. Integrating it against the literal capped
variance measure leaves exactly the whole covariance copy.

The local Schur-complement distinction is visible even at e=0. Let
`ell_bar(v)=E_(pi_y)ell_0(u,v)` use the ORIGINAL output posterior.
At its optimizer, the ratio of the source-independent h curvature to
this conditionally averaged full decision curvature is

    h_0''/ell_bar''=(c-1)/(k-1).                     (B7)

This is not a sourcewise curvature identity before that conditional
integration. For fixed c>1 it is only of order p. Dropping the first
term of B4 loses a substantial part of the resource. B7 alone does
not give the desired copy coefficient of order p^(sigma/2).

## 4. The same Gaussian backprojection Jensen gap

For a central receiver pair, temporarily relax only its individual
upper cap and keep `(s_++s_-)/2=1`. For positive t_+,t_-,

    M_k(t_+,t_-)
       :=[(t_+^(-1/(k-1))+t_-^(-1/(k-1)))/2]^(-(k-1))
        =(1/2)inf_(s_++s_-=2) [t_+s_+^k+t_-s_-^k].    (B8)

The last formula proves concavity and homogeneity of M_k as an
infimum of linear functions. Consequently, for the SAME Gaussian
backprojection and actual old tests t_i(y),

    M_k(K^*t_+,K^*t_-)-K^*M_k(t_+,t_-)>=0.           (B9)

This is precisely the loss from allowing a receiving height to depend
on the hidden Gaussian output before minimizing. The real receiving
height is fixed at its physical source and mark. B9 is a retained
resource, not permission to give it a different posterior. The true
cap can only increase the central minimum. Mean-changing source
branches still require their separate exact treatment.

## 5. A complete quadratic calibration, with every physical mark

The following is an auxiliary periodic test of B5 and B6, not a native
history or an assertion about the full selected current. Take a uniform
Haar source of mass one, one positive field

    u(z)=u_*+epsilon cos(xi.z), 0<u_*<1,

and a Gaussian convolution on that periodic phase. The other colored
field is zero. Choose epsilon small enough to keep 0<u<1. The physical
jump symbol is `|L^T xi|^sigma`, normalized by
`int(1-cos(w.L^Txi))nu(dw)=|L^Txi|^sigma`. Put

    t=xi^T Gamma xi,
    A=p k(k-1)u_*^(k-2)(u_*^k+e)^(p-1),
    B=p(1-p)k^2u_*^(2k-2)(u_*^k+e)^(p-2),
    G=A-B=g_e''(u_*).                               (B10)

At fixed p,e the exact second variation is

    N_e(K)=g_e(u_*)+(epsilon^2/4)[A-B exp(-t)]+O(epsilon^3),
    U_e=g_e(u_*)+(epsilon^2/4)G+O(epsilon^3).         (B11)

Indeed K attenuates the cosine by exp(-t/2), its mean square is 1/2,
and the second derivative of x->(x+e)^p gives exactly B. The joint
Bregman floor B5 has the full-stable second variation

    Floor=(a_0 epsilon^2/2)
                     [G+B(1-exp(-t))]|L^Txi|^sigma
                     +O(epsilon^3).                (B12)

One can verify B12 either from B4 or from its Hessian. If the optimal
decision is linearized, the Gaussian cross term supplies exp(-t).
The Schur complement gives G, and the remaining conditional-variance
term is B(1-exp(-t)). In particular, it is exactly the Gaussian
backprojection resource lost when only B7 is retained.

For completeness, the same coefficient follows by assigning at this
single instant `A_(a_0)u=0` and differentiating the variational value:
the cosine amplitude has derivative `a_0 |L^Txi|^sigma epsilon`.
This is just a check of source completion, not a claimed native source
construction. The full stable integrals in B12 are literal; smooth
periodicity gives a quadratic small-mark majorant and a bounded tail.

## 6. The full capped variance integral and its scale

Let beta=sigma/2 in (0,1), and use

    nu_beta(ds)=beta/Gamma(1-beta) s^(-1-beta)ds.

For a literal variance cap B_cap>0, define

    H_beta(x)=[Gamma(1-beta)]^(-1)
                       int_0^(2x) exp(-v)v^(-beta)dv.

Layer cake, including the entire capped tail, gives exactly

    int [1-exp(-2(s wedge B_cap)|L^Txi|^2)]nu_beta(ds)
       =2^beta |L^Txi|^sigma H_beta(B_cap|L^Txi|^2).    (B13)

Here 0<=H_beta<=1 and
`H_beta(x)<=C_beta min(x^(1-beta),1)`. In particular the small
frequency behavior depends on the cap. The copy at intensity c_obs
has second variation

    Copy=(c_obs epsilon^2/4) B exp(-t) 2^beta
             |L^Txi|^sigma H_beta(B_cap|L^Txi|^2)
             +O(epsilon^3).                           (B14)

For fixed p,e, the passage of the quadratic expansion through the
whole variance integral follows from its differentiated small-variance
bound `C_(p,e) epsilon^2 min(s,1)`; the cap tail remains in B13.

Assume for this fixed-covariance calibration that

    B_cap ||Gamma^(-1/2)L||^2 <= A_cap < infinity.       (B15)

Then `B_cap|L^Txi|^2<=A_cap t`. For fixed c>1,

    G/B=(c-1)/(k(1-p))
                 +(k-1)e/[k(1-p)u_*^k]
       >=rho_p:=p(c-1)/[c(1-p)].                      (B16)

For every t>0,

    [rho_p+1-exp(-t)]
       /[exp(-t) H_beta(A_cap t)]
       >=C_(beta,c) min(1,A_cap^(beta-1)) p^beta.       (B17)

To prove it, for t<=1 use `1-exp(-t)>=t/2` and the small-x upper
bound in B13. The resulting quotient is bounded below by a constant
times `A_cap^(beta-1)(rho_p+t)t^(beta-1)`. Its minimum occurs at
t of order rho_p and is a positive constant times rho_p^beta.
For t>=1 the quotient is bounded below by a fixed positive constant.
These estimates prove B17 without suppressing any mark or copy tail.

Comparing B12 and B14, a sufficiently small coefficient

    c_obs <= a_0 C_(beta,c)
                         min(1,A_cap^(beta-1)) p^beta           (B18)

is paid by the isolated joint physical floor at the exact quadratic
level, uniformly in e>=0 and u_*>0 for which the expansion is taken.
It is the desired power p^(sigma/2). The balance uses BOTH terms in
B12. At normalized frequencies t much smaller than p the fixed-power
curvature G suffices; at frequencies above p the conditional-variance
term B(1-exp(-t)) supplies the additional resource.

For e=0, frequencies t proportional to p make the ratio in B17 of
order p^beta, so that scale is sharp for this isolated quadratic floor
at a fixed nonzero normalized cap. The same limiting calibration holds
for e=exp(-L_0/p) and a fixed u_* with L_0>c log(1/u_*), since then
e/u_*^k is exponentially smaller than p. This is not a limitation on
what an additional native paired source or optimized residual row can
pay. At c=1 the unfloored G vanishes, and this particular floor alone
has no uniform positive copy coefficient at arbitrarily small
frequencies.

## 7. What the calculation suggests and what remains unproved

B4--B6 and B9 identify a real resource that must survive a complete
proof: a source receiver cannot depend on the hidden Gaussian output.
B17 shows in a full-mark quadratic model why retaining that resource
can support a p^(sigma/2) capped-copy coefficient even though the
pointwise Hessian fraction B7 is only of order p.

The calculation does not establish its nonlinear analogue for an
arbitrary actual prior or actual cap field. It also assumes the fixed
normalized cap bound B15. The RTO covariance has no deterministic
bound of that form; replacing B15 by an honest annealed comparison is
another unproved step. A random cap factor may not be pulled through
an observer-dependent decision loss. Finally the rough residual row,
all mean-changing branches, and the original source reserves remain
in the complete current. None is paid merely by this calibration.

Version note: the first saved source, Git blob
`e486ced70f3a35491aeb016e14e6c74958e16fad`, is preserved at
`../versions/potential_power_joint_bregman_and_capped_copy_frequency_balance_e486ced7.md`.
Before independent review, B7 was made explicitly conditional on the
original output posterior. Its ratio is not an individual-source
Hessian identity. No subsequent displayed coefficient is changed.
