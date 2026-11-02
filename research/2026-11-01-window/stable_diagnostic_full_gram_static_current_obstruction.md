# A full future Gram does not give a static vertical absorption of Student current

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact static same-prior calibration; independent audit requested.
It is NOT an actual evolving kinetic law and does not refute an integrated
chronological current theorem. Its purpose is to test the proposed direct
Gaussian integration-by-parts/vertical-ODG shortcut at the same prior.

## GSC1. A capped binary pair with an explicit shear current

Work in scalar phase space. Let k be the isotropic degree-three Student
density on R^2. For a displacement z of length D, observe

    mu=(delta_0+delta_z)/2,       nu=delta_z

through k, and write its psi entropy as f(D). Rotational invariance makes
it a function of D alone. It is continuously differentiable, by the
Student kernel's integrable derivatives and bounded relative scores.
The observed ratio is everywhere at most two. Moreover

    f(0)=psi(1),       lim_(D->infinity) f(D)=psi(2)/2>psi(1).

The last limit follows from asymptotic separation of translated
probability densities, or by truncating them to fixed disjoint balls.
Thus there exists a fixed D>0 with f'(D)>0. Choose fixed a0,b0>0
with a0^2+b0^2=D^2.

Fix R>0, let S tend to zero, and use the ACTUAL SAME static priors

    mu_S=(delta_(0,0)+delta_(S a0,R b0))/2,
    nu_S=delta_(S a0,R b0).

They have masses one and the latent cap nu_S<=2mu_S. Observe them
through the full-phase Student with A=diag(S^2,R^2). Along its kinetic
shear A_u=exp(uJ)A exp(uJ^T), the whitened displacement has length

    D_u^2=(a0-u R b0/S)^2+b0^2.

The exact Student identity P_St=-partial_u F therefore gives

    P_St=(R/S)[a0 b0 f'(D)/D]=c0 R/S,   c0>0.       (GSC1)

Its sign can also be reversed by reversing one component of the
displacement. This is not a claim about an absolute current only.

## GSC2. Add the entire independent lower-active future clock

Let the auxiliary clock have the genuine fixed master intensity with
small-q lower stable floor, stable upper bound, and a fixed upper cutoff.
Put alpha=sigma/2<1, let its time length be ell, and write its full
Gaussian covariance as

    Sigma_ell=tau sum q_r L_(r-s)L_(r-s)^T,
    L_a=(-a theta,theta),     |theta|=1.

Use S=ell^(3/2), exactly the fine Student scaling admitted in the
fixed-master criterion. Let Q_ell=sum q_r. Then

    Sigma_vv<=tau Q_ell,
    Sigma_xx/S^2<=tau Q_ell/ell.

The pure-jump stable subordinator has Q_ell/ell->0 in probability.
One direct proof splits marks above epsilon ell: their probability
is at most C ell^(1-alpha), while the expected sum of marks below
epsilon ell, divided by ell, is at most C(epsilon ell)^(1-alpha).
The velocity block tends to zero as well; the cross block is controlled
by positive-semidefinite Cauchy--Schwarz. Consequently

    diag(S,R)^(-1) Sigma_ell diag(S,R)^(-1)
                                        ->0 in probability. (GSC2)

This does not contradict the inverse-Gram estimate: the full Gram is
positive almost surely but becomes small in the rescaled observation.
Nor is convergence of its normalized EXPECTATION claimed. Rare large
q marks can prevent that stronger statement.

The rescaled Student current (S/R)P_St is a continuous functional of
this extra Gaussian covariance at zero. To check this without a current
limit assumption, convolve the fixed rescaled Student density, its x
derivative and its velocity first-moment kernel with that Gaussian.
They converge in L1. The old density is positive, ratios are bounded
by two, normalized x scores are uniformly bounded, and the Student
velocity first-moment kernel is integrable. These facts give convergence
of the current integral. They also give the uniform bound

    |(S/R)P_St|<=C

for EVERY extra Gaussian covariance. Therefore GSC2 and bounded
convergence imply, for the full retained auxiliary clock,

    (S/R) E P_St ->c0>0.                            (GSC3)

## GSC3. Neither the Gaussian current nor vertical dissipation repairs it

The Gaussian noise contributes its own physical current. The same
Student x-score bound and the cap two give

    |P_G|<=C S^(-1) E[|G_v| |Sigma_ell].

Since the fixed master clock has finite first q moment,
E|G_v|<=C sqrt(ell). Hence

    (S/R) E|P_G|<=C sqrt(ell)/R ->0.                 (GSC4)

In particular the Gaussian term cannot cancel the positive leading
Student current in this calibration. Its sign need not be guessed.

On the other hand, common vertical entropy dissipation for the same
pair is uniformly finite. The fixed-R Student's relative v Hessians
and logarithmic shift moderation survive any common Gaussian
convolution. For the bounded-q master channel they give

    0<=J_v<=C_R integral_0^Q q nu(dq)<infinity,      (GSC5)

uniformly in S, ell and the auxiliary clock. The source cap and masses
here are fixed, independent of ell. Any rank-one vertical ODG fraction
compares terms inside this already bounded vertical budget.

For any fixed 0<h<=1/2 and any fixed coefficients, GSC3--5 contradict a
universal STATIC same-prior upper estimate

    E P_phys <= C_R/h + C_R E J_v

as ell tends to zero along S=ell^(3/2). The same holds with P_St in
place of P_phys. The cap two is then compatible with the actual
upper cap 1/h. Thus merely revealing the full Gram, integrating by
parts in its Gaussian noise, and absorbing into vertical dissipation
cannot close the current criterion for arbitrary priors.

The limitation is essential: mu_S,nu_S have NOT been shown to be a
family of actual recent/whole kinetic populations on a fixed time strip.
A free-moving binary pair already illustrates why a large instantaneous
current can persist for only a short time. An estimate using the actual
chronology, the source-age relation, or a signed time telescope is not
refuted. Those are precisely the additional inputs still needed beyond
the paid current difference in DPT.
