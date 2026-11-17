# Independent audit of the stronger Gaussian endpoint and affine force clock

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GEL27 version 1.

Reviewed source:
`notes/joint_current_gaussian_endpoint_upgrade_and_linear_affine_clock.md`,
Git blob **40f5c07803bd11eee8a950cee804f95d0f271626**.

The bounded-cutoff endpoint argument, actual last-reset conditional
covariance floor, weighted within-color interpolation, fixed-width
linear clock, and its stated one/two-dimensional schedule are checked
below. Section 6 adds a separately identified reviewer-derived faster
schedule; it is not attributed to the frozen source version.

## 1. The endpoint cutoff does not use an illegal unbounded generator

On the support of psi_R and its derivatives, |v|>=R-1/R. Multiplication
by the Gaussian ground gives a full Cb2 bound C R^2 exp(-aR^2): the
Gaussian at R-1/R differs from exp(-aR^2) by a bounded factor, and
each derivative introduces at most another factor R. The original
increment-even operator therefore has the stated GLOBAL bound on
L_q(g psi_R), including its entire receiving tail.

Using L_qg>=c<v>^(-p0)-Cg in the exact conjugation gives

    L_Q psi_R
       <=A_R exp(a|v|^2)-c psi_R exp(a|v|^2)<v>^(-p0)
                                                    +C psi_R.

On the nonzero support of psi_R the restoring coefficient is at least
c exp(aR^2)R^(-p0). It eventually dominates the last constant term.
This reconstructs GEL4 with a genuine negative k_R psi_R.

The test psi_R is bounded and Cb2 for each fixed R. GSN/GLG's critical
endpoint moment pays its absolute full generator, so h_R(t)=E psi_R
is absolutely continuous and obeys the displayed scalar differential
inequality. Its actual Gaussian eta initial tail is bounded by
C R^(D-2)exp(-2aR^2), also in D=1 after changing the constant.
Solving the inequality gives the forcing ratio

    A_R/k_R=C R^(p0+2)exp(-2aR^2).

This dominates the initial tail and proves GEL5 uniformly from age
zero through the fixed horizon. Tail integration then gives every
deterministic-time exponential moment with exponent strictly below
2a. No claim at exponent 2a, and no maximal or arbitrary-stopping-time
upgrade beyond the old exponent a, is made. In particular the proof
does not apply the infinite positive receiving generator of
exp(b|v|^2), b>a.

## 2. Conditional endpoint moments and exact same-output time comparison

For c<c1<2a, Holder pairs the deterministic endpoint moment at c1
with a polynomial moment of the displacement. The latter follows
from the already proved subcritical Gaussian maximal tail. This
justifies the mixed anchor expectation in GEL7 without a maximal
exponential moment at c>a.

The same positive anchor factor is integrated against each ORIGINAL
color birth measure before taking the quotient. Thus GEL8 has no
revealed birth location and no inverse color mass. Its constants
depend on the fixed exponent margins, as explicitly stated.

For the time comparison, X'=V and the unchanged Student score give

    |partial_t rho_i|/rho_i
       <=C epsilon^(-1) E_i[|PV||Y]
       <=C epsilon^(-1)sqrt(ell).

This is for the same source-free ordinary cohort and the same output
y. The copied densities are positive and time absolutely continuous,
so integration over delta=c0 epsilon/sqrt(ell) gives a fixed positive
ratio rho_i(s,y)/rho_i(t,y). No phase density or pointwise derivative
of q is used.

## 3. Actual last reset gives the improved covariance floor

The selected last reset has the genuine constant rate a_* and true
eta receiver. Its post-reset no-later-reset law is the actual residual
law, with its correct compensated drift. On the compact receiving
ball its full drift and complete bracket are uniformly bounded.
GAC's stopped estimate includes exit overshoots and supplies the
uniform positive affine Gram contribution on post-reset no-exit paths.

For clarity, deleting the exit event from (A+b.v)^2 costs
C delta(A^2+|b|^2), not just the fluctuation term C delta|b|^2. The
same smaller structural delta choice in GAC8 absorbs both losses.
No compact restriction on the incoming velocity is needed here,
because the source rate is constant and the fresh receiving velocity
is restricted independently to the fixed ball.

On the retained post-reset path the position displacement is at most
2delta<=C epsilon. Hence the Student kernel at the true endpoint
dominates a fixed multiple of its value at the ACTUAL incoming X_s,
uniformly in y. Integrating the exact last-reset formula over the
window of length delta/2 and using the copied-density time comparison
gives the full Gram lower bound c delta rho_i(t,y)(A^2+|b|^2).

The fixed positive age buffer places this entire window after every
declared original birth. Division by the same rho_i(t,y), followed
by A=-b.E_i[V|Y=y], proves

    Sigma_i(t,y)>=c epsilon/sqrt(ell) Id.

The count record, receiver, and original color all remain literal.
This proof avoids the older birth-anchor epsilon^beta loss at this
particular covariance step.

## 4. The force interpolation is linear in the actual risk

GAC supplies K<=C exp(a|V|^2)<V>^(-p0). Fix theta>1/2 and a/theta<c<2a.
GEL8 implies E_i K<=C epsilon^(-beta theta). For the within-color
fluctuation Z=b.(V-mu_I), Holder applied BEFORE the covariance floor
gives

    E_y[K Z^2]
       <=C(E_y Z^2)^(1-theta)
                 (E_y[exp(a|V|^2/theta)Z^2])^theta.

The strict exponential margin absorbs |V|^2. The conditional means
have squared size at most C ell, so the second expectation is bounded
by C|b|^2 epsilon^(-beta)ell. Since E_y Z^2=b^T Wb and
|b|^2<=(b^T Wb)/kappa_epsilon, this yields the stated weighted
covariance comparison, proportional to b^T Wb itself.

The Bernoulli component has the exact weights

    E_y[K tau_b^2(I-p)^2]
       =tau_b^2 p(1-p)[p E_0K+(1-p)E_1K].

Combining the two components with the exact original-color residual
identity gives E[e^2K]<=C epsilon^(-eta)ell^(3theta/2)R,
eta=theta(beta+1). The powers follow from
kappa_epsilon^(-theta)=C epsilon^(-theta)ell^(theta/2).
This is a same-output, same-original-color estimate, not an arbitrary
future-field weighted error inequality.

Finally, the full matrix sector and Young give
2e b.m_Q-J<=2e^2K-J/2. This proves the fixed-width linear physical
clock with the full negative work retained. Its coefficient is
explicitly width dependent. All new integrability needed in this
step is supplied by the deterministic endpoint upgrade.

## 5. The source's schedule and exact boundary price

With z'=K0 epsilon^(-2)ell^2, the pressure J coefficient is made at
most 1/4 and its risk coefficient is bounded. The remaining physical
coefficient integrates against
dt=K0^(-1)exp(-2z)ell^(-2)dz. For eta<2 the displayed integral is
finite, exactly as claimed. The parameter range m<beta<3 and
1/2<theta<2/(beta+1) is nonempty for m=1 and m=2.

From -R'<=A'R-J/4-beta z'L2 one obtains
(exp(A)R)'>=exp(A)(J/4+beta z'L2), so the sign of GEL22 and the
resulting positive lower face are correct. The exact multiplier
exp(nu Delta z) remains. Finite positive terminal widths suffice;
no zero-width identity or pointwise fine face from a time-integrated
budget is asserted.

The hypotheses of GAC's full immutable moment identity are retained.
No global classical Gaussian adjoint is needed for that particular
identity, and none is inferred by this audit.

## 6. Reviewer-derived faster schedule in every observed dimension

There is no upper bound on the positive observation speed z' in the
proved positive-width ledger. Consequently the source's dimensional
restriction is a restriction of its PARTICULAR schedule, rather than
of the fixed-width clock. Keep any fixed beta>m and theta in (1/2,1),
set eta=theta(beta+1), and instead choose

    z'=K[exp(2z)ell^2+exp(eta z)ell^(3theta/2+2)],
    ell=1+z,       z>=z0>=0.                            (GEL-A1)

The first term absorbs the pressure J part exactly as before. The
physical risk coefficient satisfies

    c_epsilon/z'
       <=(C/K)[exp(-2z)ell^(-2)+ell^(-2)].              (GEL-A2)

Thus its integral from z0 to ANY finite z1 is uniformly bounded for
EVERY eta, and hence for every fixed observed dimension m. The
physical duration obeys

    int_(z0)^(z1) dz/z'
       <=K^(-1)int_(z0)^infinity exp(-2z)ell^(-2)dz.

Choose K structurally so this path lies in the same buffered physical
strip. Every finite z1 is reached at a positive physical time, and
the limiting duration is finite. No actual zero-width operation is
introduced. The sharper speed changes the duration, not the exact
observation integral int nu z'dt=nu(z1-z0).

The same integrating-factor calculation therefore gives, in all fixed
observed dimensions,

    R(t1)>=c(epsilon_1/epsilon_0)^nu R(t0),

with the SAME retained J and noise-core integral as GEL22. Any use
of the native time-integrated fine budget must still average compatible
translated starting times, as in PJD; the speed choice does not create
a pointwise-in-time fine trace.

This reviewer-derived extension removes the schedule's dimensional
restriction but leaves the entire Student boundary power. It is not
a communication theorem or a target resolution.

## Exact supporting versions

GSN27 v1: 52f55be84a1069fdd195627714488a30d665ca57, source chain and
full Gaussian moments read in full; root audit
e84736bb76670498bb5881b9d3a90140f4f5b7c5.
GLG27 v1: 6b1c9bd46e05b4bc651b473158e90b86c73b57b8, independently
audited here at d851ab5170645ba0dfee6a0933eb4189abc50ef9.
GAC27 v1: c5ed7b56f27c1e7e12edbe338dce85758e9c38df, full source read;
root audit 4204124051f1f1e394f7324817002d2d4a0bd250.
PJD27 v1: 7c4456fac3bac84b92c570fd5897ce467114bdbb.
SSC27 v1: 7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90.
The new cutoff, last-reset floor and exponent interpolation were
reconstructed above rather than accepted from those labels.
