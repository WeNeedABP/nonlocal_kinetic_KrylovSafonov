# Scale-resolved projective matrices and their exact kinetic current

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: proved rescaling and current identities; the all-scale
determinant/current closure is not proved.

This extends `geometry_projective_matrix_positive_reaction.md` (PMR,
Git blob `4dcef68acd1b0451c632e298d8b8a335a5ebec52`). A single bounded
positive matrix reaction cannot exclude a singular no-jump population
of a finite-activity process. The small-scale factor r^(-sigma) and
the exact accompanying current therefore must be retained.

## PSC1. Integrable projective kernels in every dimension

For an integer m>=1 define

    psi_m(z)=(1,z)/(1+|z|^2)^m,
    Q_m(z)=psi_m(z)psi_m(z)^T,
    w_m(z)=(1+|z|^2)^(-(sigma+4m)/2).

The same full-row inequality as PMR holds:

    L Q_m(z)+C_m Q_m(z)>=c_m w_m(z)I_(d+1).             (PSC1)

Here the row is stable-comparable in z, and the constants depend on m
as well as the original structural parameters. To verify the only
new step, put R=sqrt(1+|z|^2), b=z/R,
`A=(c_0+c_v.z)/R^(2m)` and `B=c_v/R^(2m-1)`. At increments Rh the
normalized scalar difference is

    [(A+B.h)/(1+2b.h+|h|^2)^m]-A.                       (PSC2)

On |h|<=1/4 its denominator stays uniformly away from zero. Its
weighted L2 norm with weight |h|^(-d-sigma) is bounded below by
`c_m(A^2+|B|^2)`, uniformly in |b|<=1. Here is a compactness proof
with all injectivity conditions exposed. Restrict to the compact set
`A^2+|B|^2=1, |b|<=1`. The integral is continuous on that set by the
uniform O(|h|) bound at zero and sigma<2. If its minimum were zero,
the analytic identity

    A+B.h=A(1+2b.h+|h|^2)^m

would hold on a ball. For A=0 it forces B=0. For A!=0 its right side
is a polynomial of degree 2m>=2 with nonzero top homogeneous term,
and therefore cannot be affine. Both cases contradict normalization.
The minimum is consequently positive.

The centered small-jump estimate is bounded by
`C_m R^(-sigma)(|A|+|B|)`, and the large-jump Cauchy--Schwarz estimate
is unchanged. Inverting the definitions gives
`|c|^2<=C R^(4m)(A^2+|B|^2)`. PMR's carré-du-champ argument now
proves PSC1 with weight R^(-sigma-4m).

Pointwise, Q_m and z_iQ_m are bounded for every m>=1. For integration
over all observation centers in velocity dimension d, choose

    4m>d+3.                                             (PSC3)

Then Q_m, every z_iQ_m, and w_m are integrable on R^d. This condition
must not be omitted: the m=1 matrix Q_1 has tail of order |z|^(-2),
and is not an integrable center kernel in arbitrary dimension.

## PSC2. Fixed center, arbitrary positive scale

Fix an observation center a in R^d and a scale r>0. Put

    Q_(r,a)(v)=Q_m((v-a)/r),
    w_(r,a)(v)=w_m((v-a)/r).

Under v=a+rz the original velocity generator acquires exactly the
factor r^(-sigma), while its multiplier retains the same evenness
and bounds. Therefore

    L_v Q_(r,a)(v)+C_m r^(-sigma) Q_(r,a)(v)
       >=c_m r^(-sigma) w_(r,a)(v)I_(d+1).              (PSC4)

The center and scale are external parameters in this identity. No
derivative of a measurable coefficient is introduced.

For an actual kinetic occupation define

    M_(r,a)=integral Q_m((v-a)/r)mu(dv),
    J_(r,a),i=integral [(v_i-a_i)/r]Q_m((v-a)/r)mu(dv),
    S_(r,a)=integral L_v Q_(r,a)(v)mu(dv),
    m_(r,a)=integral w_m((v-a)/r)mu(dv).

The physical current is EXACTLY

    F_(r,a),i=a_i M_(r,a)+r J_(r,a),i.                  (PSC5)

Consequently, for each fixed a,r,

    (partial_t+a.grad_x)M_(r,a)+r div_x J_(r,a)=S_(r,a),
    S_(r,a)+C_m r^(-sigma)M_(r,a)
                  >=c_m r^(-sigma)m_(r,a)I_(d+1).     (PSC6)

At fixed a, the matrix current relative to the constant transport
velocity a has absolute size at most C_m r times the base measure.
It has not been discarded or estimated as a bounded divergence.
Replacing a or r by a function of (t,x) creates additional chain-rule
terms. Such a replacement is not authorized by PSC6, especially when
the singular hyperplane data are only measurable.

## PSC3. Center integration and the affine-hyperplane kernel

Under PSC3, Fubini gives exact finite center masses. With

    A_m=integral Q_m(z)dz,       b_m=integral w_m(z)dz,

one has

    integral M_(r,a) da=r^d A_m m_base,
    integral m_(r,a) da=r^d b_m m_base,
    integral |J_(r,a)| da<=C_m r^d m_base.               (PSC7)

A_m is positive definite: the integrand square
`(c_0+c_v.z)^2/(1+|z|^2)^(2m)` cannot vanish almost everywhere for a
nonzero c. Radial symmetry makes its time-velocity off-diagonal blocks
zero and its velocity block a positive multiple of the identity.

On a base fiber supported on `n.v=b`, each individual matrix
M_(r,a) has kernel vector

    c_(r,a)=((n.a-b)/r,n),                              (PSC8)

because `c_(r,a).(1,(v-a)/r)=(n.v-b)/r`. The kernel vector changes
with a. Thus the positive definite center integral in PSC7 does not
by itself contradict the rank deficiency of every individual matrix.
Taking the determinant after center integration would lose exactly
the affine-fiber information that is needed.

## PSC4. The remaining obligation

The favorable production and scalar loss both have size r^(-sigma),
whereas the relative physical current has size r. These scale factors
are real and useful; they do not justify an estimate on the divergence
of that current at the singular base carrier.

A complete pressure argument must retain the matrix rank information
at each a,r, the true physical-time faces, and the r div_x J term.
In particular, choosing a base smoothing length much larger than
r^(1+sigma) may tame a particular absolute derivative estimate but
does not by itself pay the limit in which that smoothing is removed.
The single-scale finite-activity diagnostic and the inherited
singular-base normal-trace obstruction remain relevant. No
determinant entropy or spatial density conclusion is inferred here.
