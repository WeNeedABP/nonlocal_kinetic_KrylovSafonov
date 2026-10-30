# Quantitative Osgood hyperplane tubes from a shifted logarithmic lattice

Date: 2026-10-30. Author: /root.
Status: complete quantitative auxiliary theorem; independent audit requested.

QCG's first-success bound extends to every fixed concave Osgood modulus.
Averaging the offset of a logarithmic lattice selects many useful trials
even when their intensities q(h) are not monotone. The result gives an
explicit tube modulus in terms of the scale integral already proved to
diverge in OGE. Critical powers with logarithmic losses have simple rates.
The unrestricted Holder problem remains unresolved.

## QOG1. Exact scale-function hypotheses

Use QCG1/SHP1's existing actual stable kinetic law, with optional extra
uncompensated receiving resets of predictable rate at most Q<infinity.
Fix t>=tau>0, terminal velocity bound B, and a compact spatial carrier E.
Let n:E->R^d and c:E->R be continuous, with |n|=1. Write

    Omega_B(r)=sup_(x,y in E, |x-y|<=r)
                         [B|n(x)-n(y)|+|c(x)-c(y)|].

Suppose deterministic functions R:(0,h_0]->(0,infinity) and
q(h)=h R(h)^(-sigma) satisfy

    R is continuous and nondecreasing,      R(h)->0 as h->0,
    0<q(h)<=q_0,
    Omega_B(2hR(h))<=R(h)/8,
    integral_0^(h_0) q(h) dh/h=infinity.                (QOG1.1)

Here q_0 is the small structural trial constant from OGE/SHP. Decrease
h_0, if necessary, so h_0<tau, all spatial arguments are in the admitted
modulus range, and

    Q R(h_0)^sigma <= c_1/4.                          (QOG1.2)

This last condition is omitted when Q=0. It pays the reset loss relative
to EVERY q(h), since Qh/q(h)=Q R(h)^sigma and R is nondecreasing.

For 0<epsilon<R(h_0)/4, define

    h_epsilon=inf{h in (0,h_0]:R(h)>=4epsilon},
    J_epsilon=integral_(h_epsilon)^(h_0) q(h) dh/h.      (QOG1.3)

Continuity and monotonicity imply 0<h_epsilon<=h_0 and
R(h)>=4epsilon for h>=h_epsilon. Also h_epsilon->0, so J_epsilon->infinity.
Then the tube event G_epsilon satisfies

    G_epsilon={X_t in E, |V_t|<=B,
                          |n(X_t).V_t-c(X_t)|<=epsilon},
    P(G_epsilon)<=C exp[-c sqrt(J_epsilon)].            (QOG1.4)

The constants depend only on the structural trial bounds; the modulus,
initial observation time and fixed reset rate enter through R,q,h_0.
Enlarging C pays the bounded range of J_epsilon. No monotonicity of q
is asserted or needed.

## QOG2. Choose the logarithmic lattice by averaging its offset

Put L_epsilon=log(h_0/h_epsilon), and define

    qhat(l)=q(h_0 exp(-l)),       0<=l<=L_epsilon.

For any stride u>=log4 and offset a in [0,u), retain the finite list

    l_j=a+ju<=L_epsilon,       j=0,1,...,
    h_j=h_0 exp(-l_j),         R_j=R(h_j).

The next annulus endpoint is defined by h_(j+1)=exp(-u)h_j even if the
next index falls below h_epsilon and is not itself retained as a trial.
Thus each retained R_j is at least 4epsilon and the ratio is

    theta=exp(-u)<=1/4.

Tonelli and the disjoint partition of [0,infinity) into intervals
[j u,(j+1)u) give the exact averaging identity

    integral_0^u sum_(j>=0, a+ju<=L_epsilon)
                        qhat(a+ju) da
       =integral_0^(L_epsilon) qhat(l)dl=J_epsilon.     (QOG2.1)

Consequently some deterministic offset a has

    sum_j q(h_j)>=J_epsilon/u.                        (QOG2.2)

It is selected using only the deterministic scale function, not a
sampled trajectory, a future event or the initial label. No Riemann-sum
comparison or regularity of q is hidden in this step. An offset with
this positive sum necessarily gives a nonempty finite list of trials.

## QOG3. First successful trial and ratio optimization

Apply SHP's actual one-jump construction at the selected consecutive
annuli. The conditional success probabilities are at least c_2 q(h_j),
with structural c_2>0, after the bounded-reset loss in QOG1.2. Their
failure product is therefore bounded by

    exp[-c_2 sum_j q(h_j)]<=exp[-c_2 J_epsilon/u].      (QOG3.1)

On a successful trial, tube membership requires a remaining-future
velocity excursion larger than delta R_j, where delta=1/100. Its
conditional probability is at most

    C theta q(h_j)+Q theta h_j
       <=D theta,
    D=(C+c_1/4)q_0.                                 (QOG3.2)

All constants from the stable maximal estimate, including delta, are
absorbed in C. The estimate follows from the original predictable stable
compensator plus the probability of any extra reset. No conditioning on
a noise-free future is performed.

Use the disjoint FIRST-success events exactly as in QCG4. Their total
probability is at most one, so (QOG3.2) is paid only once. Equations
(QOG3.1)--(QOG3.2) yield

    P(G_epsilon)<=exp[-c_2 J_epsilon/u]+D exp(-u).     (QOG3.3)

For large J_epsilon set u=sqrt(c_2 J_epsilon), which is at least log4.
Both terms have exponent -sqrt(c_2 J_epsilon). The remaining bounded
range is paid by enlarging the constant. This proves (QOG1.4).

This proof is finite at every positive tube width. It does not infer a
uniform rate from qualitative martingale convergence. It also does not
summarily discard future excursions at each scale; their probabilities
are conditioned at the endpoint of the first successful trial.

## QOG4. Every fixed concave Osgood modulus supplies the scale functions

Assume Omega_B(r)<=omega(r) near zero, where omega is continuous,
nondecreasing, concave, positive away from zero, omega(0)=0, and

    integral_0 dr/omega(r)^(1+sigma)=infinity.          (QOG4.1)

Apply OGE3--6 to the concave modulus omegahat(z)=omega(2z).
Its Osgood integral diverges by a constant change of variables.
If omegahat is Lipschitz near zero, choose R(h)=A h^(1/sigma) with A
large, then restrict h_0. Otherwise OGE constructs the natural scale
through

    h=ell/[C_* omegahat(ell)],
    R_nat(h)=C_* omegahat(ell),
    R(h)=max(R_nat(h),(h/q_0)^(1/sigma)).              (QOG4.2)

The resulting R is continuous, nondecreasing and tends to zero. Concavity
makes enlargement by the clipping term improve the modulus inequality.
OGE5 proves the divergent integral of q(h)=h/R(h)^sigma, retaining the
endpoint term in its change-of-variables identity. These are exactly the
hypotheses in QOG1. Restrict h_0 to pay the fixed reset rate and the
observation window; divergence at zero is unchanged.

Thus a fixed concave Osgood modulus gives a UNIFORM quantitative tube
modulus (QOG1.4), even though no simple power formula for it need exist.
This strengthens qualitative OGE/SHP while retaining their additional
spatial regularity hypothesis. It does not manufacture that hypothesis
from measurable conditional normals.

## QOG5. Critical power with one logarithmic loss

Suppose, on a sufficiently small spatial scale,

    Omega_B(r)<=H r^(1/p)[log(e/r)]^beta,
    p=1+sigma,           0<=beta<=1/p.

Put a=beta p in [0,1]. Suitable explicit scales, after choosing large A
and small h_0, are

    L(h)=log(e/h),
    R(h)=A h^(1/sigma) L(h)^(a/sigma),
    q(h)=A^(-sigma)L(h)^(-a).                         (QOG5.1)

The logarithm of 1/(2hR(h)) is comparable to L(h) at small h. The
critical powers cancel, leaving Omega_B(2hR(h))/R(h) bounded by a
constant times H A^(-sigma/p), so a fixed large A gives the required
1/8 margin. R is increasing in h on a sufficiently small interval.
Bounded-reset losses are paid by decreasing h_0, since R(h)->0.

At R(h_epsilon)=4epsilon, logarithms give
L(h_epsilon) comparable to log(1/epsilon). Therefore

    J_epsilon is comparable to
      [log(1/epsilon)]^(1-a),       if 0<=a<1,
      loglog(1/epsilon),            if a=1,

up to fixed additive constants at the lower observation scale. Equation
(QOG1.4) consequently gives, for all sufficiently small epsilon,

    P(G_epsilon)<=C exp[-c (log(1/epsilon))^((1-beta p)/2)],
                                             0<=beta<1/p,       (QOG5.2)

and at the logarithmic endpoint,

    P(G_epsilon)<=C exp[-c sqrt(loglog(1/epsilon))],
                                             beta=1/p.         (QOG5.3)

QCG is beta=0. These estimates are not asserted optimal. Constants and
the admitted small-epsilon threshold may depend on H,beta and the fixed
structural/observation/reset data.

## QOG6. Every finite iterated-log endpoint

For a fixed integer m>=1, suppose

    Omega_B(r)<=H [r product_(k=1)^m log_k(1/r)]^(1/p), (QOG6.1)

where log_k denotes the k-fold iterated natural logarithm and r is small
enough that all displayed factors are positive. Let log_0 L=L and

    ell_m(L)=product_(k=0)^(m-1) log_k L.

Explicit scales comparable to (QOG4.2) are

    R(h)=A h^(1/sigma) ell_m(log(1/h))^(1/sigma),
    q(h)=A^(-sigma)/ell_m(log(1/h)).                  (QOG6.2)

For small h these are monotone in the required direction and obey the
modulus inequality by the same cancellation as QOG5. Finite iterated
logarithms of 1/(hR(h)) are comparable to those of 1/h; the first
logarithm has a fixed leading factor and higher ones only bounded
additive corrections. A fixed larger A pays all of them.

The exact antiderivative

    integral dL/ell_m(L)=log_m L

gives, after the threshold R(h_epsilon)=4epsilon,

    J_epsilon comparable to log_(m+1)(1/epsilon)

for sufficiently small epsilon, up to fixed additive constants. Thus

    P(G_epsilon)<=C
       exp[-c sqrt(log_(m+1)(1/epsilon))].            (QOG6.3)

The number m is fixed; no uniformity in an unbounded number of iterated
logs is claimed. Each displayed modulus is used only near zero. For
more regular moduli existing RHE/TNG bounds can be stronger than these
general-purpose estimates.

## QOG7. Conditional projected-integrability consequence and remaining debt

The QCG6 covariance split works with any of the uniform tube moduli
above, provided the conditional minimum-direction/center fields satisfy
the SAME fixed modulus uniformly over kappa and the family. With tube
modulus F(epsilon), conditional Chebyshev gives

    mu{det C_v<kappa}<=F(kappa^(1/(4d)))+T kappa^(1/(2d)).

PWI then splits at kappa=|A|^(1/2). For the explicit rates in QOG5--6,
constant powers inside the iterated logarithms change only the constants,
so the same type of modulus bounds projected occupation on a small-volume
spacetime set A. Apply PWI to the full stopped occupation first, retain
its true endpoint divergence, and only then restrict observation.

Uniform conditional normal/center regularity remains unproved for the
actual target law. CGS, a separate zero-noise geometric countermodel,
shows why no inference from weighted normal currents alone is legitimate.
The actual stable production and source-to-current trace remain the
unresolved interface. No unrestricted Holder theorem or admissible
counterexample is asserted.

## Frozen sources

- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1, complete scale proof read.
- SHP, cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
  11169960ee326f45097f1dff5d8167f3aad8ee2a.
- QCG, root_quantitative_critical_hyperplane_tubes.md,
  a15310896cf7bc4c89125095f8cec0cc35b46ea9; independent audit
  cutoff_audit_quantitative_critical_hyperplane_tubes.md,
  80899efd14dfb8015cc9b82d5d08c91c8e093868.
- PWI, projected_weighted_compensated_integrability_20261027a.md,
  1d762b3b0f152ea96e8d4ef8a0125599f144223c; its cited external theorem
  and stopped-current hypotheses are retained as in QCG6.
