# Exact physical time removes mixed-time Taylor remainders

Date: 2026-11-16 UTC. Author: `/root/target_challenge`.
Identifier: **ETB26**, version 1. Status: proved same-box source bound;
independent audit requested before any complete-cover application.

TBE26's frozen calibration shows a remaining loss from the total-order
Taylor remainder: time derivatives consume orders otherwise available
for position/velocity oscillations. For a cubic physical-time profile,
time can instead be kept EXACT in a Bernstein representation. Only the
two space/velocity coordinates require a remainder. The following bound
is for the same complete real-mark support branches as TBE26.

## 1. Exact time controls of each fixed-support branch

Fix one physical-time piece and one complete rectangular leaf

    J_t x [u_c-r_u,u_c+r_u] x [v_c-r_v,v_c+r_v].

Here u=x/P is normalized position and v remains physical velocity.
Choose any actual even mark support theta with `|theta|<=1`, constant
over this leaf. Its full integral `ell_theta[f]` is a linear function
of f and satisfies `ell_theta[f]<=A[f]`. The inherited mark partition
constructs one such theta, retaining all real increments and tails.
The two source upper branches are

    g_s=s(Tf-cL0f)-d ell_theta[f],  s in {+1,-1},
    R_f <= max(0,g_+,g_-).                                  (ETB1)

Let the exact real Fourier representation of f use modes
`exp(i(kappa_u u+kappa_v v))`, with
`kappa_u=2pi n`, `kappa_v=pi m/R`. Restrict its Bernstein time controls
to J_t. Differentiate in PHYSICAL time before restriction, as in the
audited STR engine, then elevate the derivative controls to the same
degree as f. If the profile has degree D, each g_s has degree at most
D in the restricted normalized time parameter tau. Thus

    g_s(t,u,v)=sum_(j=0)^D B_j^D(tau) G_(s,j)(u,v).          (ETB2)

The basis is nonnegative and sums to one. A uniform bound for every
G_(s,j) therefore bounds g_s on the WHOLE time interval. Time-degree
elevation beyond D is also legal, but is not needed in the first
calibration below.

Write h_u=u-u_c and h_v=v-v_c. For each control j,

    G_j(u,v)=Re sum_k [C_(j,k)+h_v E_(j,k)]
                         exp(i(kappa_u u+kappa_v v)),       (ETB3)

where, with f_j and (f_t)_j denoting exact restricted/elevated Fourier
coefficients and mu_m the fixed signed-support multiplier,

    C_(j,k)=s(f_t)_(j,k)
        +[s c |kappa_v|-d mu_|m|+s v_c i kappa_x] f_(j,k),
    E_(j,k)=s i kappa_x f_(j,k),  kappa_x=2pi n/P.           (ETB4)

Both the v_c contribution and the remaining affine physical-velocity
term are retained. There is no replacement of v by normalized velocity.

## 2. A two-coordinate Taylor polynomial and its complete remainder

Take total degree p>=1 in `(h_u,h_v)`. The polynomial derivative
coefficient for orders (a,b), a+b<=p, is the real part of

    sum_k exp(i phase_center) [
       C_(j,k)(i kappa_u)^a(i kappa_v)^b
       + 1_(b>0)b E_(j,k)(i kappa_u)^a(i kappa_v)^(b-1)].    (ETB5)

The p-th Taylor polynomial P_j uses these derivatives divided by
`a!b!`. Its range on the complete centered rectangle is enclosed by
the exact rational two-dimensional tensor-Bernstein transformation
from TBE26. Let U_j denote its outward upper bound.

For a real z, the integral Taylor remainder of exp(iz) obeys

    |exp(iz)-sum_(l=0)^p (iz)^l/l!| <= |z|^(p+1)/(p+1)!.

This follows by integrating the (p+1)-st derivative, whose modulus is
one, on the real segment. In ETB3 put
`z=kappa_u h_u+kappa_v h_v` and
`rho_k=|kappa_u|r_u+|kappa_v|r_v`. The C term is expanded through
degree p; the h_v E term is expanded through degree p-1 so that its
TOTAL degree is p. Consequently the full rectangle error is at most

    R_j=sum_k [ |C_(j,k)| rho_k^(p+1)/(p+1)!
                    +r_v |E_(j,k)|rho_k^p/p! ].             (ETB6)

Every term in ETB6 is computed with outward rational/dyadic arithmetic.
This is a uniform error bound, not sampling. In particular, no time
Taylor term is hidden in the remainder.

Combining time positivity, ETB5 and ETB6 yields

    sup_leaf g_s <= max_j(U_(s,j)+R_(s,j)),
    sup_leaf R_f <= max(0,max_(s,j)(U_(s,j)+R_(s,j))).        (ETB7)

The controls may separately have different remainders; the code takes
the maximum of their individual sums, not an unsupported cancellation
of errors. The minimum of ETB7 and a previously certified TBE26 bound
on the SAME leaf is valid. No assertion is made that the raw ETB bound
always improves the raw TBE bound.

## 3. Exact arithmetic and four frozen calibration boxes

`../code/challenge_exact_time_bernstein_source_bound.py` implements
ETB4--7. It reuses the frozen physical-time controls and full-mark
support engine, and contains a direct two-dimensional rational
Bernstein transform. Fifty-six exact monomial reconstruction checks
are run before the calibration. It never edits the active TBE26 run.

At 96-bit outward precision, p=5 and tensor degree10 in each of u,v,
the same four complete boxes from TBE26 give the following upper
bounds. Decimal values in this table are rounded UP from the exact
dyadic results; the machine receipt retains every integer endpoint.

| Physical-time interval | u interval | v interval | TBE26 upper | ETB26 upper | Valid minimum |
|---|---|---|---:|---:|---:|
| `[7/8,1]` | `[0,1/16]` | `[-1,-3/4]` | 84.042390 | 11.169443 | 11.169443 |
| `[5/8,3/4]` | `[0,1/16]` | `[0,1/4]` | 34.338597 | 5.145850 | 5.145850 |
| `[3/4,7/8]` | `[1/4,5/16]` | `[1/2,3/4]` | 12.431248 | 13.817740 | 12.431248 |
| `[15/16,1]` | `[0,1/32]` | `[-1,-7/8]` | 0.696909 | 0 | 0 |

The additional ETB work took about 0.28--0.34 seconds per box on this
run, beyond the independently computed TBE leaf. These are timing
observations, not complexity guarantees. On the last box both fixed
support branches are strictly negative after their full remainders,
so zero is a valid upper bound for the positive-part residual there.

The full calibration receipt is
`../results/challenge_exact_time_bernstein_same_box_calibration.json`.
It binds the exact old profile, all options, its source code, the TBE
dependency and every old complete leaf plus new control upper bounds.
This certifies FOUR specified boxes only, not a complete cover of Q.

Exact bindings: the new code is Git blob
`c8bc00df4b5b2d89f13ec3b1ae4bddd69090aa84`; the calibration receipt is
`c0114bf045c1f69b1223201a5c7c0a59f72d54e8`. TBE26's unchanged engine
is `c51e86210619ea58737f7edb43101d1f5be8a8fe`, independently audited
at `../audits/root_audit_tensor_bernstein_source_enclosure.md`, blob
`8b31ff311ec621b7430b3c2c0d7d372ac4e13979`.

## 4. Next concrete use

After independent audit, ETB7 can cap selected leaves of a frozen
complete TBE26 cover. The unmodified old bound remains valid on every
unselected leaf; replacing a selected bound by a smaller certified
bound on the identical box preserves coverage. Full-mark support can
be reconstructed from the bound exact input and the leaf center if
the compact old receipt omitted its mark partition.

No new global source value is claimed here. Any later postprocessing
must bind the original complete-cover receipt, exact input, replacement
leaf indices and new outward bounds. The ongoing profile006 cover has
not been silently changed or interrupted by this calibration.
