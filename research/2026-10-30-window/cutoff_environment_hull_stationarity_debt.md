# Environment lifts, periodic coordinate changes, and the stationary tag gate

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact conditional identities and an actual scalar-law diagnostic;
no stationarization of the ancient sharp family is asserted.

The question is whether QST/UTM can be applied to a time-dependent sharp
spatial decoder by adjoining its time-translation environment and taking
an invariant law. The issue persists even if existence of that invariant
law and retention of the decoder are provisionally granted.

## EHS1. What a stationary environment extension would give

Work in d=1 with beta,kappa>0 and an actual law

    dX=(V-kappa X)ds,       dV=-beta V ds+dM.

The even predictable stable multiplier lies in [lambda,Lambda]. Suppose
an auxiliary environment has a measurable flow theta_s on a space E,
and suppose an invariant joint path law of (Omega_s,X_s,V_s,I) has
actually been obtained, with

    Omega_s=theta_s Omega_0,       I constant,
    I=chi(Omega_s,X_s) a.s. at almost every s.        (EHS1.1)

These are hypotheses for the following analysis, not conclusions of an
abstract compactness assertion. Conditional on I=i, the PHASE process
has constant one-time marginal pi_i because the whole extension is
stationary and the tag is immutable. UTM applies to these two phase
laws, irrespective of the environment dependence of the predictable
row. If both prior masses p_i are positive, it gives

    E Var(I | X) >= c_R min(p_0,p_1)>0.              (EHS1.2)

On the other hand (EHS1.1) gives E Var(I | X,Omega)=0. The conditional
variance identity therefore reads exactly

    E Var(I | X)=E Var(chi(Omega,X) | X).            (EHS1.3)

Thus the stationary lower bound is a positive ENVIRONMENT-REVEAL
defect. It is not a contradiction to a decoder depending on Omega.
To obtain a contradiction one must additionally remove that defect,
or retain the tag as a function of the stationary spatial coordinate
without observing a changing environment.

## EHS2. Conditioning on the environment removes the needed stationarity

Disintegrate a stationary extension over the environment invariant law
eta. For simplicity suppress the tag; the same formulas hold for each
unnormalized tagged measure. Write mu_omega for the conditional phase
measure. In the Markov skew-product notation its consistency is

    mu_(theta_s omega)=P_(omega,s)^* mu_omega.        (EHS2.1)

For history-dependent actual rows, the analogous statement retains the
necessary past in the environment. It still expresses evolution along
the environment orbit, not invariance of one fixed mu_omega.

Let D_E be the derivative along the environment flow. Stationarity
tested against phi(omega)F(x,v) gives

    int [D_E phi(omega) int F dmu_omega
              +phi(omega) int G_omega F dmu_omega] eta(domega)=0,
                                                               (EHS2.2)

where G_omega is the actual OU kinetic generator. In the periodic case
omega=theta in R/PZ this is simply the distributional forward equation

    partial_theta mu_theta=G_theta^* mu_theta.       (EHS2.3)

For the spatial projection define the locally finite signed current

    j_theta(dx)=int (v-kappa x)mu_theta(dx,dv).

Local integrability follows, after averaging theta, from the bounded
monotone spatial primitive times bounded velocity-sign test used in
SOA2. Disintegration gives it for almost every theta. The exact
conditional spatial continuity equation is

    partial_theta mu_theta^X+partial_x j_theta=0.    (EHS2.4)

The SOA/QSP/QST stationary argument needs partial_x j=0 and, more
strongly, the stationary product-test identity with no time derivative.
Conditioning on theta leaves the term partial_theta mu_theta^X in
(EHS2.4). For QST's velocity-dependent test, it similarly leaves the
theta derivative of its conditional weighted phase measure. No total
variation bound for that distributional derivative is supplied by
stationarity of the extended process.

Averaging theta cancels the derivative and restores the stationary
phase identities. It simultaneously erases the environment variable
in the decoder, producing exactly (EHS1.3). Merely conditioning on
the entire deterministic environment path does not help: in the
periodic example that path is already determined by theta.

Conditioning on a SHIFT-INVARIANT sigma-field, such as an environment
ergodic-component label, does preserve stationarity. It only preserves
spatial readability if chi can be recovered from that invariant label
and X. Recovering the instantaneous environment phase is a different
condition and is not justified by ergodic decomposition.

## EHS3. The conditional-stationarity failure occurs for an actual scalar row

Take a two-sided symmetric sigma-stable Levy process L, normalized by
E exp(i eta L_t)=exp(-t|eta|^sigma), and fix 0<epsilon<1. Put

    a(theta)^sigma=1+epsilon cos(theta).

Let Theta be uniform on R/(2pi Z), independent of L, and define

    V_s=int_(-infinity)^s exp(-beta(s-r))a(Theta+r)dL_r,
    X_s=int_(-infinity)^s A(s-r)a(Theta+r)dL_r,
    A(u)=int_0^u exp(-kappa(u-r))exp(-beta r)dr.     (EHS3.1)

These deterministic stable integrals exist because their kernels have
finite sigma power integral. They give an actual conservative kinetic
OU law with scalar positive bounded time-periodic jump multiplier
proportional to 1+epsilon cos(Theta+s). The extension
(Theta+s mod 2pi,X_s,V_s) is stationary by the translation invariance
of the two-sided stable noise and the uniform initial phase.

Conditional on Theta=theta, the velocity characteristic function at
time s is

    E[exp(i eta V_s) | Theta=theta]
        =exp(-|eta|^sigma C(theta+s)),
    C(theta)=int_0^infinity exp(-beta sigma r)
                                  [1+epsilon cos(theta-r)]dr.

With gamma=beta sigma, direct integration gives

    C(theta)=1/gamma
        +epsilon[gamma cos(theta)+sin(theta)]/(gamma^2+1). (EHS3.2)

This is nonconstant. Therefore the conditional phase law given the
environment at time zero is NOT one-time stationary, despite genuine
stationarity of the whole extension. The example uses a smooth scalar
row, not a hypothetical irregular or singular process. It is not an
immutable-spatial-tag counterexample; it diagnoses the exact premise
that would fail when applying UTM conditionally on the environment.

## EHS4. Periodic affine rescaling cannot rectify a general decoder for free

The Lamperti OU parameters satisfy beta=1/sigma and
kappa=1+1/sigma, so beta differs from kappa. Write

    A=[[-kappa,1],[0,-beta]],       Z=(X,V)^T.

Consider a deterministic affine coordinate change with a positive
time change,

    Z_tilde_(tau(s))=B(s)Z_s+b(s),
    tau(0)=0,        tau'(s)>0.                     (EHS4.1)

Assume B is invertible and C1, and B,b,tau' are P-periodic. Require
that this change preserve the SAME centered OU drift A at every phase
point, and preserve the property that every jump is vertical. These
requirements are necessary if one intends to invoke QST/UTM in their
stated centered-OU class without a new drift theorem. They imply

    B'+BA=tau' AB,       b'=tau' Ab,
    B(s)e_2 is a multiple of e_2.                   (EHS4.2)

The last condition is B_12(s)=0. The matrix equation gives

    B(s)=exp(A tau(s))B(0)exp(-As).

Let Q=int_0^P tau'(s)ds. Periodicity yields

    exp(AQ)B(0)=B(0)exp(AP).

Taking determinants gives Q=P. Thus B(0) commutes with exp(AP).
Since beta differs from kappa, exp(AP) has distinct eigenvalues and
is a nonconstant affine polynomial in A. Hence B(0) commutes with A.
Write its lower-triangular form as [[a,0],[c,d]]. Direct multiplication
then gives c=0,d=a. Therefore

    B(s)=a exp(A[tau(s)-s]).

The upper-right entry of exp(Au) is

    (exp(-beta u)-exp(-kappa u))/(kappa-beta),

which vanishes only at u=0. Verticality forces tau(s)=s for every s,
and B(s)=a times the identity. Finally b'=Ab and periodicity imply
b=0, since both eigenvalues of A are strictly negative.

Thus the only such periodic affine transformation is a CONSTANT
common scaling of X,V (with the identity time change). A fixed choice
of a different OU center can of course be subtracted once; it does
not supply a time-periodic translation of a moving classifier.

This rigidity does not forbid every nonlinear coordinate construction.
It shows that periodic rescaling or translation is not an available
free normalization within the exact OU class. A nonlinear map would
have to check its transformed increments, evenness, drift, and
ellipticity separately; those requirements cannot be inferred from
its ability to straighten the decoder's level sets.

## EHS5. A valid sufficient condition and the actual open obligation

If a stationary extension with a retained immutable bit satisfies

    I=chi_*(X) a.s.

for one environment-independent Borel function chi_*, then UTM5
immediately contradicts positive masses for both colors. More
generally, one may condition on a shift-invariant environment label
provided both colors retain positive conditional masses and their
decoder depends only on that label and X.

What has not been established for the sharp family is that its
time-dependent decoder becomes invariant in this sense under a
Lamperti/environment limit. Retaining the full instantaneous
environment can preserve readability but gives (EHS2.4), not
conditional stationarity. Erasing it gives stationary phase laws but
leaves the positive reveal defect (EHS1.3). The ancient sharp
two-time modulus and alpha log T budget must control that defect
through some additional argument if this route is to close.

Even the existence/decoder-retention part of an environment-hull
limit needs its own topology and closure argument. Weak convergence
of bounded classifier functions does not preserve the assertion that
I is a deterministic function of their limiting environment and X.
The identities above deliberately grant that assertion and show the
remaining obstruction after it has been granted.

Sources checked: SOA, `scalar_stationary_kinetic_ou_spatial_ac.md`,
blob d7392f7d01a3cdf5a0d9f9b6396c949cddb9a65f; QST,
`cutoff_stationary_ou_spatial_translation_modulus.md`, blob
7bf3a658c43d92d57c6df5932d852b9447a2ba9f; UTM,
`scalar_uniform_time_erased_minorization.md`, blob
0e5f43bceb9c9a246216dde257a026596339b993. The inherited SCL/STE
logarithmic information and two-time modulus are retained with their
same-prior and observation-time restrictions.

An additional inheritance check is relevant to proposed rectifications.
MCL, `../2026-10-28-continuation/counter_ac_moving_label_rigidity.md`,
blob 363d01128a03d183d9a48e0c1bc6c0f41b3305c1, already excludes a local
exact label of the form g(phi(t,x)) for any C1 scalar phase phi and
arbitrary Borel g, as well as locally absolutely continuous translating
frames. TPE, `../../moving_one_dimensional_partition_exclusion_20261027a.md`,
blob d3d0315eb644ee7bea8308243ba6dc2f21f5422a, covers deterministic BV
translating and rotating affine frames. Both sources were fetched and
read fully. Thus obtaining such a scalar rectification would already
exclude that geometry by inherited arguments. EHS4 is a rigorous check
on the proposed OU normalization, not a newly claimed exclusion class.
