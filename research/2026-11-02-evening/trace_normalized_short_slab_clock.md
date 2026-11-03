# A nontrivial normalized clock in the short-slab chart

Date: 2026-11-03. Author: `/root/trace_geometry`, following the
normalized-time observation proposed independently by `/root`.
Status: auxiliary compactness and exact-current identities;
independent audit requested. The limiting velocity need not be a
function of the chart base.

## NSC1. Data, clamp, and common observation

Use the scalar position/scalar velocity LMT law and HST assumptions,
including the ORIGINAL bounded-jump row, uniform velocity second
moment, and the exact linear signed source. Write `c=1/h`,
`I_h=[s_h,s_h+ell/c]`, and retain HST's buffered stretch
`beta_h=c 1_(s_h-h,s_h+(ell+1)h)`.
The raw endpoint extensions and all true localization terms are
exactly those of HST; none is changed here.

Choose a fixed bounded smooth nondecreasing function vartheta such that

    vartheta(r)=r on [0,ell],
    0<=vartheta'(r)<=1,
    supp(vartheta') is contained in (-1/2,ell+1/2).

Its two exterior constant values lie below zero and above ell.
At a positive common observation scale with time-kernel support less
than h/4, let `G_n=(tau_n,xi_n)` be the inverse stretched chart. Define

    Theta_n(y)=vartheta(c[tau_n(y)-s_h]).               (NSC1)

On the support of vartheta' the smoothed beta is exactly c. This
choice gives a bounded global clock, so no assertion depends on the
unbounded values of `c(t-s_h)` outside the actual slab.

## NSC2. Uniform H1 and the retained velocity measure

The inverse adjugate gives

    partial_1 Theta_n=c vartheta'(1+rho_n)/J_n,
    partial_2 Theta_n=c vartheta' j_n/J_n.              (NSC2)

Here `J_n>=c(1+rho_n)` wherever vartheta' is nonzero. Therefore
`0<=partial_1 Theta_n<=1`. The second derivative obeys

    integral |partial_2 Theta_n|^2 dy
      =integral c^2 vartheta'^2 j_n^2/J_n dt dx
      <=c integral_(supp vartheta') P_n dt dx
      <=C_ell P_*.                                    (NSC3)

The physical time interval in this integral has length at most
`(ell+1)/c`. Thus Theta_n is uniformly bounded in `H1_loc` and in
L-infinity, along fixed-h observation limits and arbitrary h-diagonals.
It has a strong L2_loc subsequence, denoted Theta, and a weak H1_loc
subsequence with the same limit.

Keep velocity as a mark and define

    ntilde_n(dy,dv)
      =c vartheta'(c[t-s_h]) nu_n(t,x,dv)/J_n(t,x) dy,
    (t,x)=G_n(y),
    mtilde_n(y)=integral ntilde_n(y,dv).                (NSC4)

Its base density is at most one. It has a uniformly bounded total
mass and velocity second moment, by changing variables and integrating
over the O(h) time interval in NSC3. Locally in the base, a subsequence
therefore converges to a positive measure

    ntilde(dy,dv)=ntilde_y(dv) dy,
    mtilde(y)=ntilde_y(R)<=1.                          (NSC5)

Velocity tightness ensures that the base mass in NSC5 is the limit of
the base masses, not only the mass of a vague velocity limit. The
pointwise first inequality in NSC2 passes to distributions and gives

    partial_1 Theta>=mtilde>=0 a.e.                   (NSC6)

In particular `mtilde>0` implies `grad Theta!=0` almost everywhere.
This is a normalized-clock statement; the unscaled physical time can
still collapse on the same sequence of charts.

## NSC3. First entropy Jacobian, without a false graph limit

For every compact smooth scalar velocity entropy eta, let c_eta,n be
HST's pulled-back compact entropy. Exact smooth algebra gives

    Jac(Theta_n,c_eta,n)
       =c vartheta' rho_eta,n/J_n
       =integral eta(v) ntilde_n(y,dv).                (NSC7)

Both potentials are uniformly H1_loc. To pass the Jacobian, use its
distributional divergence representation, with Theta_n strongly L2
and grad c_eta,n weakly L2. The right side is uniformly bounded in
L-infinity by `||eta||_infinity`. Thus the limiting identity is

    Jac(Theta,c_eta)=integral eta(v) ntilde_y(dv).       (NSC8)

The assertion is simultaneous for a countable compact-entropy family.
It does NOT replace the right side by `mtilde eta(u)`. The actual
ordinary law is monokinetic at each fixed h in its stated whole-graph
scope, but the weights and observation times vary with h. A sequence
of such graph measures can have a nonmonokinetic limit. The one-extra-
source ballistic picture is already a reason to retain this possibility.
There is no bounded-density transfer to a single fixed original phase
measure that would identify a common graph across the h-diagonal.

## NSC4. The exact current projection survives the same limit

Use exactly HST's smoothly localized ORIGINAL-row current. Write its
nonnegative multiplier as

    f_n(y,a)=phi(y) chi(c[tau_n(y)-s_h]) theta(a),

where chi has compact support in `(0,ell)`. Since vartheta is the
identity there, this is `phi chi(Theta_n) theta`. The current and its
complete divergence have uniformly bounded base variation densities
by HST4, including the signed derivative of chi.

At positive scales, the inverse derivative cancels the forward chart:

    grad Theta_n dot (T_n)_horizontal
      =f_n c rho_<a,n/J_n
      =f_n ntilde_n(y,(-infinity,a)).                  (NSC9)

HST5's strong-potential product argument applies to Theta_n as well
as to c_eta,n. It passes the WHOLE left side through
`div(Theta_n T_n)-Theta_n div T_n`. On the right, strong L2 convergence
of Theta_n and the uniform base bound on ntilde_n pay the factor chi.
Threshold integration makes the cumulative indicator continuous in
the velocity weak-limit calculation. Hence

    grad Theta dot T_horizontal
       =phi(y) chi(Theta(y)) theta(a)
          ntilde_y((-infinity,a)) dy da.               (NSC10)

No product of two unrelated weakly converging fields is passed
directly. The right side is nonnegative, as required by the forward
time orientation of the current. This is still a whole-current
identity, not an identification of any original source-history
fraction with a current subcurve family.

## NSC5. Linear births avoid the critical normalized clock

For the linear source, genuine downward births can be retained with
their incoming phase and actual source mark:

    c kappa_h(t) mu_t(dx,dv) j_A(w)nu(dw) dt da
               times 1_(v+w<a<v).                    (NSC11)

Any further nonnegative bounded cutoff of these marked births is
allowed. Their base projection is at most `C_A c mu_t(dx)dt`, because
the annular source has finite rate and bounded mark size. Since
`nu_h=B_h mu` with `B_h>=1`, common observation and chart push give,
on the actual slab where vartheta'=1,

    projection_y P_n <=C_A c rho_n/J_n dy
                       =C_A mtilde_n dy.              (NSC12)

The same conclusion holds on compact threshold strips if the phase
positive source is retained before the downward/upward cancellation.
It also holds for any uncancelled marked submeasure chosen later.
All phase/source marks remain conditional marks; no phase-space
Lebesgue density is asserted.

After the smooth localization of NSC4, the bound survives every
h-diagonal:

    projection_y P <=C_A mtilde(y)dy.                 (NSC13)

Combining this with NSC6 proves

    P({grad Theta=0})=0.                              (NSC14)

If the incoming velocity is retained as a mark, the same proof before
integrating that mark gives domination by a fixed multiple of
ntilde, on each compact threshold strip. The exact relation
`v_post=v_pre+w` can be retained jointly. This is a statement about
the actual marked birth measure, not about its original future after
one has decomposed an auxiliary current.

## NSC6. What remains after keeping this clock

HST and NSC prevent the linear births from disappearing solely into
the critical set of the NORMALIZED time coordinate. They also retain
an exact normalized-time current identity and compact-entropy
Jacobian identities with the full limiting velocity distribution.

They do not prove the inactive one-endpoint entropy formula from OIW
on an h-diagonal: that formula used a SINGLE velocity u at a positive
base-density point. A birth with incoming velocity above a threshold
can coexist here with other limiting velocities below that threshold.
The averaged right sides of NSC8 and NSC10 need not then vanish.
Nor do the statements rule out later critical-time work, identify a
physical born-only cohort with the mass-additive current subcohort,
or remove the signed cumulative-source term from its work identity.
Those are separate obligations. No target resolution is claimed.

## Dependencies and provenance

- HST `trace_short_slab_stretched_entropy_h1.md`,
  `6ac0e7170465ee5a95de30169f5479c95cf99362`; independent receipt
  `entropy_audit_stretched_short_slab_h1.md`,
  `024adac9d8cf454397fa95854bd3f62318ffc5f1`.
- LMT and RCC provide the actual original-row phase source, moments,
  raw endpoint extension, and no-cutoff threshold estimate.
- OIW and MBC provide the fixed-h graph/current distinctions and
  marked-boundary bookkeeping; they are not promoted to an
  h-uniform graph or source-future theorem here.
