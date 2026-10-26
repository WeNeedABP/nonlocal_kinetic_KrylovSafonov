# Future focusing obstructs the critical free-flight Green potential

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; separate review
requested. This is a limitation of one explicit potential, not a
counterexample to the target or to a critical Gaussian-cluster theorem.

The positive KGP theorem in `fixed_population_kinetic_green_20261025c.md`
uses a pointwise collision sign at every auxiliary flight time. One might
hope to extend its exponent range by integrating those signs first.
The following calculation does use the integrated potential. It shows
that future near-collisions create a genuine positive generator at
exponents approaching the critical spatial diagonal dimension.

## KFO1. A constant admissible model and the exact assertion

Take physical dimension d=1 and N=m+1 with m>=3. In the constant
linear-tail LTA model, the centered velocity subspace has dimension m,
and its simultaneous noise is an isotropic symmetric sigma-stable
process, 0<sigma<2. Identify this subspace with R^m. Its generator is
a positive constant times

    L psi(v)=(c/2) integral_R^m
         [psi(v+w)+psi(v-w)-2psi(v)]|w|^(-m-sigma)dw.

Each raw coordinate has a constant admissible one-dimensional stable
marginal. Thus this is already an own-coordinate coefficient model,
not an artificial change of the one-coordinate operator. The covariance
subordination follows directly from the independent Gaussian linear
marks at each common q clock and projection onto the centered subspace.

Fix kappa>0, b=2+2/sigma, and any

    m-sigma<p<=m.                                      (KFO1.1)

For r>0 define precisely the same potential as KGP,

    U_r(X,V)=integral_0^infinity
              [r^2+|X+hV|^2+kappa h^b]^(-p/2)dh.

Then there are r_j downarrow0 and configurations (X_j,V_j) such that

    (T+L)U_(r_j)(X_j,V_j)>0.                           (KFO1.2)

In fact the ratio of this generator to
(r_j^2+|X_j|^2)^(-p/2) tends to +infinity. By kinetic dilation, the
configurations can be chosen with uniformly bounded raw velocities
and positions tending to zero. Consequently no uniform positive-source
Green inequality of KGP's form holds for this potential at the critical
exponent p=m, even in this constant model and even after integrating h.

## KFO2. Blow-up at a future almost-focus

Choose orthonormal e_1,e_2 in R^m and an exponent theta satisfying

    (1+sigma)/(p+sigma-1)<theta<(1+sigma)/sigma=b/2.
                                                               (KFO2.1)

The interval is nonempty because p>1; KFO1.1 and m>=3 ensure that.
Let R tend to infinity, eta=R^(-theta), r_R=eta^2, and set

    X=e_1, V_R=R(-e_1+eta e_2),
    f_R(z)=R eta^(p-1) U_(r_R)(e_1,V_R+R eta z).

Changing variables first t=Rh and then t=1+eta s gives exactly

    f_R(z)=integral_(s>-1/eta)
      [(r_R/eta)^2
       +|-s e_1+(1+eta s)(e_2+z)|^2
       +kappa R^(-b)eta^(-2)(1+eta s)^b]^(-p/2)ds.  (KFO2.2)

Here r_R/eta=eta tends to zero, and R^(-b)eta^(-2) tends to zero
by the upper bound in KFO2.1. Write z=z_1e_1+z_perp. For every
z with e_2+z_perp nonzero, dominated convergence gives

    f_R(z) -> F(z)
       =integral_R [(s-z_1)^2+|e_2+z_perp|^2]^(-p/2)ds
       =c_p |e_2+z_perp|^(1-p).                    (KFO2.3)

For this domination, for each fixed bounded z the affine vector inside
KFO2.2 is at least |s|/2-C for large |s| and sufficiently small eta.
The tails are integrable because p>1. On compact z sets separated
from the transverse singular plane, the same argument permits two
z derivatives: the factors (1+eta s)^2 are paid by the denominator,
leaving an integrable O((1+|s|)^(-p)) tail. In particular, f_R(0)
and the Hessians on |z|<=1/4 are uniformly bounded, and f_R>=0.

## KFO3. The limiting collision sign is positive

The centered differences of f_R have a common integrable lower bound:
on |w|<=1/4 they are bounded below by -C|w|^2, and outside that
ball positivity gives the lower bound -2f_R(0)>=-C. Fatou applied
after adding this integrable negative-part bound proves

    liminf_(R to infinity) L f_R(0)>=L F(0),         (KFO3.1)

with +infinity permitted on the right.

Because F is independent of z_1, integration of the stable kernel in
that variable reduces L F(0) to a positive multiple of the isotropic
sigma-stable generator in n=m-1 transverse dimensions applied to
|y|^(-q) at y=e_2, where q=p-1.

If m-sigma<p<m, then

    0<q<n, and 0<q+sigma-n<sigma<2.

This fractional power has STRICTLY POSITIVE stable generator away
from zero. A Fourier sign verification avoids any uncertain endpoint
convention: the transform of |y|^(-q) is a positive constant times
|xi|^(q-n), as follows by Gaussian integration of its Laplace formula.
Multiplication by the generator symbol -|xi|^sigma gives a negative
constant times |xi|^alpha, alpha=q+sigma-n in (0,2). The inverse
transform of |xi|^alpha, away from the origin, is a negative constant
times |y|^(-n-alpha), by the centered Levy representation of the
alpha-stable symbol. Hence L|y|^(-q)>0 away from zero. All integrals
at the transverse receiving singularity are finite because q<n.

If p=m, then q=n and the limiting F is not locally integrable at
z_perp=-e_2. In the collision integral at z=0 that plane is away
from the source singularity w=0, and its positive integral diverges
logarithmically. Thus KFO3.1 has right side +infinity. The uniform
negative-part bound remains valid, so the conclusion is not an
uncontrolled cancellation of infinities.

In either case there is c_*>0 such that L f_R(0)>=c_* for all
sufficiently large R. Stable scaling then gives

    L_V U_(r_R)(e_1,V_R)
      =R^(-1-sigma)eta^(1-p-sigma) L f_R(0)
      >=c_* R^(-1-sigma+theta(p+sigma-1)) ->+infinity.
                                                               (KFO3.2)

Every U_(r_R) here is bounded and smooth with bounded velocity
Hessian, so its generator is an ordinary finite value. The divergent
limit is established through these legitimate regularized tests.

## KFO4. Transport cannot cancel this positive collision

The exact integrated transport identity KGP2.3 applies independently
of the collision sign and gives

    T U_r=-(r^2+|X|^2)^(-p/2)
       +(pb/2)kappa integral_0^infinity
              h^(b-1)[r^2+|X+hV|^2+kappa h^b]^(-p/2-1)dh.

The second term is nonnegative. At X=e_1 the first term is at least
-1. Combining with KFO3.2 proves KFO1.2 and the stated divergent
ratio, since (r_R^2+1)^(-p/2) tends to one.

Finally use the intrinsic dilation

    (X,V,r) -> (lambda^(1+1/sigma)X,
               lambda^(1/sigma)V,lambda^(1+1/sigma)r).

The potential scales by lambda^(1-p(1+1/sigma)), while both its
full generator and the desired source scale by
lambda^(-p(1+1/sigma)). Choose lambda=R^(-sigma). The resulting
centered velocity norm remains bounded, hence each raw velocity can
be chosen bounded by a fixed constant by setting the raw mean to zero.
The positions tend to zero and the positive generator ratio is unchanged.
Thus stopping on a bounded velocity region does not repair this
pointwise candidate at the spatial diagonal endpoint.

## Exact implication

The original per-flight radial sign loses at least two dimensions.
Integrating h can improve some individual configurations, so that
per-flight calculation alone was not a complete endpoint obstruction.
KFO instead identifies a real future-focus regime in which the integrated
candidate has the wrong sign whenever m-sigma<p<=m. It leaves open
possible improvements at p<=m-sigma, different positive potentials,
averaged identities using own-coordinate structure, and critical
Gaussian-cluster or normalized-log estimates for actual laws.
