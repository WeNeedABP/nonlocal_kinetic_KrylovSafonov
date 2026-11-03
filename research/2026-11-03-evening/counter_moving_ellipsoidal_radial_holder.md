# Moving ellipsoidal radial profiles without metric-speed bounds

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete proper-class application; independent audit requested.
Abbreviation: MER.

This extends MRH's radial class to arbitrary uniformly elliptic
time-dependent position and velocity quadratic forms. A determinant
normalization and an average over 2d actual spatial sources remove
every position-metric derivative from the reduced equation.

## MER1. Exact class and normalization

Fix q=1+sigma, 0<sigma<2. Let A(t) be a C1 symmetric positive
matrix with `m_A I<=A(t)<=M_A I`, where 0<m_A<=M_A<infinity.
Let B(t) be a Borel symmetric positive matrix with fixed bounds
`m_B I<=B(t)<=M_B I`. Let X,V be C1 center curves in B_(1/4),
and let r(t) be any Borel function in [0,r_max]. No bound is
imposed on X',V',A' or any time regularity of B,r.

Write, for z>=0,

    j_r(z)=(r^2+z)^q-r^(2q),
    Y=(x-X)^T A(t)(x-X)+j_(r(t))((v-V)^T B(t)(v-V)).

Assume that a bounded classical solution of the exact original
equation has the form `f(t,x,v)=G(t,Y)` on the moving round box
`|x-X(t)|<R`, `|v-V(t)|<R`, where 0<R<1/4 is fixed. The
complete true exterior is arbitrary and bounded. The original
measurable row retains all its allowed dependencies.

Set

    a(t)=(det A(t))^(1/d),
    A_tilde=A/a,
    B_tilde=a^(-1/q)B,
    r_tilde=a^(-1/(2q))r,
    g(t,y)=G(t,a(t)y).                              (MER1)

The essential identity is EXACT:

    j_r(z)/a=j_(r a^(-1/(2q)))(a^(-1/q)z).

Hence f=g(t,Y_tilde), with

    Y_tilde=(x-X)^T A_tilde(x-X)
             +j_(r_tilde)((v-V)^T B_tilde(v-V)),
    det A_tilde=1.                                 (MER2)

Since m_A<=a<=M_A, the normalized position matrix has bounds
`(m_A/M_A)I<=A_tilde<=(M_A/m_A)I`, the normalized velocity
matrix has bounds
`m_B M_A^(-1/q)I<=B_tilde<=M_B m_A^(-1/q)I`, and
`r_tilde<=r_max m_A^(-1/(2q))`. All these bounds are uniform.
No time derivative of a is estimated or charged as forcing.

Let beta be the OSP/TSB exponent with

    a_0=sigma/(2q), a_1=sigma/2,
    c_0=2^(-a_1)[1-(3/2)^(-a_0)],
    C_0=1/(1-a_1)+2/a_0,
    beta=min(a_0/2,lambda c_0/(4 Lambda C_0)).        (MER3)

There is a fixed moving inner phase radius rho_in>0, depending
only on the displayed uniform metric/core bounds, on which f
has a same-time Euclidean C^beta estimate for t>=1/4, with bound
C(M+H). The constants are independent of all center and metric
speeds. Full spacetime regularity on a fixed common patch is
specified in MER5; the unrestricted target is not asserted.

## MER2. The 2d actual traces cancel the normalized metric motion

For positive y choose the actual sources

    x_(j,epsilon)=X+epsilon sqrt(y) A_tilde^(-1/2)e_j,
    v_(j,epsilon)=V,
    1<=j<=d, epsilon in {-1,1}.                    (MER4)

For small fixed y these lie inside the asserted original core
and have Y_tilde=y. Thus every trace gives the SAME g(t,y).
These traces make g C1 in t and y on compact positive-y intervals;
their continuity extends g to y=0. Individual derivatives may
depend on the profile. No derivative at zero is needed.

At v=V, the actual velocity gradient of f is zero by its local
evenness about V. Write z=x_(j,epsilon)-X. Differentiating the
actual fixed-y trace and using `z^T A_tilde z=y` gives

    T f=g_t+g_y[z^T A_tilde' z
                         +2(V-X')^T A_tilde z].     (MER5)

This derivation uses neither B' nor r'. It differentiates only
the actual classical trace and the C1 position metric/centers.
The average of the linear term over epsilon is zero. Averaging
the quadratic term over j yields

    (y/d) tr(A_tilde^(-1) A_tilde')
                =(y/d) partial_t log det A_tilde=0.

Consequently the arithmetic average of all 2d material
derivatives in MER5 is exactly g_t. This is a scalar trace
identity even when A and A' do not commute.

## MER3. Exact scalar pushforward

At every source MER4, the same velocity mark w adds
`j_(r_tilde)(w^T B_tilde w)` to the reduced coordinate. Let

    s_r(z)=(r^(2q)+z)^(1/q)-r^2.

Polar integration of the original stable measure gives the exact
tail of this pushforward:

    N_t(z)=(1/sigma) [s_(r_tilde(t))(z)]^(-sigma/2)
          *integral_(S^(d-1))(theta^T B_tilde(t)theta)^(sigma/2)dtheta.
                                                          (MER6)

Indeed, in direction theta the condition is
`|w|>sqrt(s_r(z)/(theta^T B_tilde theta))`.
Thus N_t is a positive scalar multiple of TRH's N_r, and its
density is the SAME multiple of nu_r. This multiple lies between
the sigma/2 powers of the two fixed B_tilde eigenvalue bounds.
The density remains decreasing. Its exact global weak-scaling
exponents are a_0,a_1 from MER3, and N_t(1) stays between fixed
positive finite constants. The base is jointly Borel, even when
B(t),r(t) have no time continuity. These are precisely TSB's
time-dependent-base hypotheses.

## MER4. True exterior and pointwise reduced source

Put `m_tilde=m_A/M_A` and choose, for example,
`Y_0=m_tilde R^2/64`. All traces MER4 with 0<=y<=3Y_0
lie within distance sqrt(3)R/8 of X, so |g(t,y)|<=M there.
Multiply g by a scalar cutoff equal to one on [0,2Y_0] and
zero on [3Y_0,infinity), obtaining a bounded extension U on
[0,infinity). Choose a fixed delta_0<R/4 so small that

    sup_t j_(r_tilde(t))(lambda_max(B_tilde(t))delta_0^2)<=Y_0.

Such a structural positive delta_0 exists by the uniform bounds
in MER1. At each source 0<y<=Y_0, all actual receivers with
|w|<=delta_0 remain in the original classical core, and their
values agree with U at `y+j_(r_tilde)(w^T B_tilde w)`.

First discard the TRUE original tail |w|>delta_0 at absolute
cost C Lambda M delta_0^(-sigma). Extend only the retained
inner-extremal inequalities and T f from a.e. to every source,
using local classical continuity and local Hessian domination.
At the actual traces, restore U's bounded auxiliary tail at
another C Lambda M delta_0^(-sigma). No continuity of the true
far exterior, B(t), or r(t) is used in this essential-source step.

The complete scalar extremal interval [M^-U,M^+U], with base
MER6, is identical at all 2d sources. Each material derivative
MER5 belongs to this interval up to `H_*=H+C Lambda M`.
Average its upper and lower bounds separately and use MER2's
trace cancellation. This proves

    M^-U-H_*<=U_t<=M^+U+H_*              on 0<y<=Y_0.

Project U_t onto this interval and interpolate the two extremizing
rows. The resulting Borel scalar coefficient is in [lambda,Lambda]
and the actual pointwise scalar source is bounded by H_*.
Apply TSB on the positive half-line after restricting physical
time to [1/8,1] and using its fixed positive buffer t>=1/4.
The fixed affine time rescaling changes no ellipticity ratio.
Its positive-start finite
chains and subsequent continuity limit handle y=0 without a
uniform derivative there, exactly as in MRH.

## MER5. Return to phase space and retain the temporal scope

Uniform normalized metric bounds give a fixed rho_in<=R/4 such
that `Y_tilde<=Y_0/4` whenever
`|x-X(t)|,|v-V(t)|<=rho_in`. To see this explicitly, if
M_x,M_v,r_* are the upper normalized bounds from MER1, then

    Y_tilde <=[M_x+q(r_*^2+M_v R^2)^(q-1)M_v]rho_in^2.

Choose rho_in so the right side is at most Y_0/4. The same
formula differentiated in x,v gives a uniform spatial Lipschitz
bound for Y_tilde on these moving boxes. The scalar C^beta
estimate therefore gives the claimed same-time Euclidean
C^beta estimate for f, with C(M+H), independently of all speeds.

For full spacetime regularity require a FIXED outer phase patch
inside those moving boxes throughout the buffered interval.
For example, `|X(t)|,|V(t)|<=rho_in/4` on [1/8,1] makes the
fixed patch `|x|,|v|<=rho_in/2` admissible. On a smaller fixed
patch and t>=1/2, apply the inherited STF2 bridge to the ACTUAL
kinetic equation, obtaining the characteristic time exponent
beta/sigma. Undoing its bounded-velocity spatial shift with the
same-time Euclidean estimate gives full Euclidean exponent

    beta/max(1,sigma).

The reduced scalar time modulus at fixed y is not composed
through a rapidly changing Y_tilde. If the centers and all
metrics/scales are fixed, that direct composition is valid and
gives the stronger full Euclidean exponent beta instead.

## MER6. Dependencies and retained limitation

TSB is `root_time_dependent_one_sided_base.md`, frozen Git blob
`26f13fefb22cee6a9b62e8dc942ba805bcd6de1a`; its independent audit
is `counter_audit_time_dependent_one_sided_base.md` at
`a7aee824de9ef0a406561e43694f3c6c15d25bb7`.
The original kinetic time bridge is STF2,
`same_time_sharp_failure_profiles_20261027a.md`, recovery blob
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.

MER keeps a scalar ellipsoidal-profile identity inside a fixed
core. It eliminates arbitrarily rapid elliptic shape motion as
an escape within that class, but general kinetic profiles need
not satisfy such an identity. The unrestricted saved target
remains unresolved.
