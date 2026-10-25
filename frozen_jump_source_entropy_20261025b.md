# Frozen-jump source entropy under Gaussian observation

Date: 25 October 2026. Author: `/root/extremal_profiles`; the log-Jacobian
motivation and the zero-mean refinement were discussed with
`/root/signed_transport`. Status: complete auxiliary candidate, self-checked;
separate review requested. This is an endpoint channel estimate, not an
occupation theorem, path relative-entropy bound at infinite activity, or a
resolution of the target.

## FJE1. The transformed Gaussian channel costs only derivative contrast

Let J be an arbitrary old-source label with law pi. Given J=j, let z_j
be its old phase point and F_j:R->R an odd increasing bi-Lipschitz map with

    0<l<=F_j'(y)<=L<infinity

almost everywhere, uniformly in j. All maps and old points are measurable
in j. Let Y_s be an independent N(0,s) random variable, s>0, and set

    Z_j=F_j(Y_s).

The heat-martingale interpolation in TTC satisfies these hypotheses:
F_j is the heat convolution of the frozen odd tail map at its remaining
Brownian time. The statement also permits the original nonsmooth tail
map itself, since the one-dimensional change-of-variables formula applies
to a bi-Lipschitz map.

For every j,

    D(Law(Z_j) || N(0,L^2 s)) <= log(L/l).          (FJE1.1)

Indeed, writing h for differential entropy,

    h(Z_j)=h(Y_s)+E log F_j'(Y_s)
          >=(1/2)log(2 pi e s)+log l,
    E Z_j^2<=L^2 s.

Inserting these two bounds into the Gaussian cross-entropy formula proves
FJE1.1. The entropies are finite: the Jacobian logarithm is bounded and
the Gaussian source has finite entropy. No derivative of the map with
respect to j, the old phase point, or the jump-clock size is used.

Let P be the joint law of (J,z_J+e_v Z_J). Let R retain exactly the same
old-source label and old phase point but replace Z_J by an independent
N(0,L^2s) variable. Chain rule gives

    D(P||R)<=log(L/l).                              (FJE1.2)

The phase law may be singular in position; the joint relative entropy
is interpreted as that of probability measures on the same source/output
space, not through a presumed phase density. Applying any common
independent observation channel to the outputs only decreases this bound.

## FJE2. Centering improves the observed small-jump cost quadratically

First observe the scalar output through an independent N(0,A) noise,
A>0. Let P_j^A=Law(Z_j+G_A) and
R^A=N(0,A+L^2s). There is a constant C depending only on L/l such that

    D(P_j^A||R^A)
       <=C min{1,(L^2s/A)^2},                      (FJE2.1)

uniformly in j,s,A. The same inequality holds for the joint old-source/
observed-output laws after inserting any old translations z_j.

Here is the full small-ratio argument. Oddness and |F_j(y)|<=L|y| imply

    E exp(theta Z_j)=E cosh(theta Z_j)
                <=E cosh(theta L Y_s)
                 =exp(theta^2 L^2s/2).             (FJE2.2)

Thus Z_j is centered and subGaussian with variance proxy L^2s. If Z'_j
is an independent copy, direct Gaussian integration gives

    1+chi^2(P_j^A||G_A)=E exp(Z_j Z'_j/A).          (FJE2.3)

The equality follows by writing the two Gaussian-mixture densities and
using

    integral G_A(y-z)G_A(y-z')/G_A(y)dy=exp(zz'/A).

All interchanges are nonnegative. Put r=L^2s/A. For r<1, apply FJE2.2
conditionally on Z'_j, and then use an independent standard Gaussian H:

    E exp(Z_j Z'_j/A)
       <=E exp(L^2s (Z'_j)^2/(2A^2))
       <=E exp(r^2 H^2/2)
        =(1-r^2)^(-1/2).

Consequently D(P_j^A||G_A)<=chi^2(P_j^A||G_A)<=r^2 for r<=1/2.
To change the Gaussian reference, let m=E Z_j^2/A>=0. The exact identity is

    D(P_j^A||G_(A+L^2s))
      =D(P_j^A||G_A)
          +(1/2)[log(1+r)-r(1+m)/(1+r)].           (FJE2.4)

Since log(1+r)-r/(1+r)<=r^2/2, the last bracket contributes at most
r^2/4. Thus a bound2r^2 is sufficient for r<=1/2. For r>1/2,
data processing applied to FJE1.1 gives log(L/l). Enlarging the
constant, for example to C=2+4log(L/l), proves FJE2.1 for every ratio.

Centering matters. For an arbitrary nonzero-mean perturbation, the term
linear in Z_j Z'_j need not cancel in FJE2.3, and an O(s/A) bound may be
all this argument provides. The frozen odd maps in TTC have the centering
required here.

## FJE3. Full Gaussian covariance, posterior mismatch, and source labels

Let the independent observation be a nondegenerate Gaussian in phase
space with covariance Sigma. The scalar jump acts in the velocity
direction e_v. Set

    A=(e_v^T Sigma^(-1)e_v)^(-1).                   (FJE3.1)

Whitening the Gaussian and rotating its signal direction reduces the
comparison to FJE2, with an independent identical orthogonal Gaussian
factor under both laws. Equivalently A is the vertical Schur variance.
The reference output given j is the Gaussian with mean z_j and covariance
Sigma+L^2s e_v e_v^T. We therefore have the actual joint comparison

    D(P_(J,O)||R_(J,O))<=C min{1,(L^2s/A)^2}.       (FJE3.2)

For standard Borel source/output spaces, the relative-entropy chain rule
then gives

    D(P_O||R_O)
      +E_(P_O) D(P_(J|O)||R_(J|O))
        =D(P_(J,O)||R_(J,O)).                      (FJE3.3)

Thus both marginal discrepancy and averaged source-posterior discrepancy
are paid by the same bound. This assertion compares to the Gaussian
reference posterior formed from the SAME old-source law; it does not
replace that posterior by an independent label.

Conditioning on the old phase point z_J, the Gaussian reference output
is independent of the remaining map label. Hence

    I_P(J;O | z_J)<=C min{1,(L^2s/A)^2}.            (FJE3.4)

Without the extra Gaussian observation, the analogous conditional
information is bounded by log(L/l). In contrast, absolute old-source
information I(J;O) is not bounded by derivative contrast. Even with all
maps identical and linear (so the relative-entropy cost is zero), choose
M equally likely old velocities separated by a distance D much larger
than the noise scale. Rounding the observed velocity recovers the label
with arbitrarily small error. The elementary entropy bound
H(J|O)<=H(error)+P(error)log(M-1) then makes I(J;O) arbitrarily close to
log M. This explicitly rules out silently deleting the old-state label
when using the log-Jacobian correction.

## FJE4. Stable-clock integration: finite at a fixed observation scale

Take alpha=sigma/2 in(0,1), use endpoint s=q at a clock mark q, and hold
the observation Schur variance A>0 fixed. The bound is integrable against
the stable clock intensity:

    integral_0^infinity min{1,(L^2q/A)^2}q^(-1-alpha)dq
       =(L^2/A)^alpha[1/(2-alpha)+1/alpha].         (FJE4.1)

For a full stable future covariance over physical horizon h, TCG3's
negative moment yields E A_h^(-alpha)<=C/h. The Poisson/Palm argument
therefore gives a C/h upper bound for the expected sum of these local
observed-jump comparison costs per unit physical time. Only current
counted marks are cut off in this assertion; the full future covariance
is retained exactly as in the repaired TCG4.

This is a joint endpoint KL cost, so it does not factor a posterior
gradient out of an expectation involving the same random covariance.
It is nevertheless critical in h: its integral at h=0 diverges. A
cross-scale cancellation or a different observation argument is still
required. The bound does not supply one merely because the coefficient
maps share the bounded derivative label T'.

## FJE5. What must not be inferred

At finite clock cutoff, unsmoothed endpoint KL can be summed along the
actual discrete jump history, giving at most log(L/l) per event relative
to the corresponding Gaussian-reference transitions. The number of events
diverges at zero cutoff. The observation-refined cost in FJE2–4 concerns
a separately defined observed channel at each jump; summing it does not
automatically equal the path entropy of one consistent smoothed process.

In particular, two Brownian interpolations with different diffusion
coefficients can have singular PATH laws even while their endpoint KL
is uniformly bounded. No path Girsanov assertion is made here. Likewise,
the comparison does not pay absolute information about old spatial labels,
does not turn conditional spatial entropy into the projected spatial
entropy, and does not construct a clock-averaged entropy telescope.

The remaining exact task is to connect the finite observed-jump KL cost
to an actual common-scale posterior loss or directly to physical-time
occupation. All original kernel hypotheses and the explicit actual-law
construction in LTB would have to remain in that connection.
