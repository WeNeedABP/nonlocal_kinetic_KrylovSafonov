# Independent reconstruction of the pressure-pair anchor algebra

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate read: rank_pressure_pair_anchor.md, local Git blob
105fd6c100f9f6b6d0fea77b477544cf5b369a7f.
Requested scope: PPA7--10, including the covariance identities they
use. Verdict: NO_GAP_FOUND in this portion, conditional on the
physical-observation chart, moment/tightness, coverage and actual
crossing identifications stated elsewhere in that note. This is not
an independent audit of PPA11's coverage or the new PPA13 extension.

## APA1. Check the two-velocity identities

For conditional mean a, variance s^2, entropy mean b_eta and covariance
Cov(eta(V),V), the pressure-pair density is sigma (v-v')^2/(2s^2).
Thus its secant integral is sigma Cov(eta(V),V)/s^2=j_eta/D.
For its affine interpolant at zero, direct expansion gives

 (1/2)E[(V-V')^2 L_eta(V,V';0)]
        =E[V^2]E[eta(V)]-E[V]E[V eta(V)].

Dividing by s^2 proves sigma b_eta-a ell_eta, exactly PPA11.
This check retains both labels and makes no graph substitution.

## APA2. Sobolev lift and Jacobian passage

The inverse derivatives give c_a=G alpha-j alpha-b_eta beta and
c_b=G beta+b_eta J+integral L_eta(.;0)dlambda. The first derivative
is uniformly bounded: |j|<=Lip(eta)pi and pi(1+q)<=D, while
|b_eta|<=C+Lip(eta)(|a|+sqrt(pi q)) and D>=1+a^2+pi q control
b_eta beta and b_eta J. The affine-interpolant bound and the second
label moment give the stated L2 bound on c_b. This establishes a
genuine W1,2 lift, rather than multiplying chart gradients into a
singular BV derivative.

The two smooth Jacobians expand to

    Jac(t_e,c_e)=b_eta,e J_e,
    Jac(m_e,c_e)=ell_eta,e-G_eta,e J_e.

Uniform convergence of t_e,m_e,c_e and weak L2 convergence of their
gradients pass these distributional Jacobians through the divergence
formula. The ordinary-mass right sides use the stated strong
conditional-moment convergence and the chart pushforward. The
secant term is a bounded continuous label test for smooth eta. The
affine term has linear label growth, paid by the stated uniform
second-moment tightness. These are the correct requirements for
PPA17--18; no strong convergence of inverse matrices is necessary.

## APA3. Regression and the two endpoint tests

On J>0 set c=beta/J. Solving the two limiting linear equations using
alpha delta+beta^2=J gives

    c_eta,b=delta eta(c)-c ell_eta+G beta.

Comparison with the direct b-derivative gives
integral L_eta(v,v';c)dlambda=(delta-J)eta(c). The sign of the secant
term is correct.

For eta(v)=|v-c| the affine interpolant at c is zero on nonstraddling
pairs and equals 2|(v-c)(v'-c)|/(|v-c|+|v'-c|) on strictly straddling
pairs. Smooth even compact-kernel approximations have a uniform
O(epsilon) interpolant error: if neither endpoint lies in the smoothing
interval the formula is exact, and otherwise the secant Lipschitz
bound controls the error. Thus there is no straddling mass.

For the quadratic the interpolant is exactly -(v-c)(v'-c). Smooth
linear-tail truncations are dominated by C[(v-c)^2+(v'-c)^2], so the
second label moment permits the limit. On the surviving nonstraddling
support this expression is nonpositive; its zero integral forces
one endpoint to equal c. The argument does not force both endpoints.

The tests centered at c=u(z) are obtained from a single full-measure
set for countably many smooth rational-center approximations and
truncations, followed by continuity and the label-moment bounds. This
legitimately handles the varying Borel value c on J>0. No representative
on J=0 is selected by this algebra.
