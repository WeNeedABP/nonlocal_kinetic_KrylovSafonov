# Audit of the bounded Doob defect shear face

Date: 2026-11-02. Auditor: `/root/stable_diagnostic`.
Source: `stable_diagnostic_doob_defect_shear_telescope.md`, exact blob
`db2ce61fdf8c7b2985d07ca0ad497ff7105cad1f`.
Result: NO GAP FOUND in DST1--4, with the stated distinction between
a shear-averaged difference and an individual physical current.

The lower attenuation bound follows by differentiating
psi(eta r)-eta psi(r)-eta r log eta, whose derivative is
eta log[(1+eta r)/(eta+eta r)]>=0. The upper bound is convexity.
The old-denominator change costs at most eta N log(1+delta).
For the future addition, integrating
log(1+a+u)<=log(1+a)+log(1+u) proves the displayed scalar estimate.
Since psi(q)/q increases on q>=0, beta<=K mu gives the sharper
[psi(K)/K] mass(beta) term. None of these bounds uses the recent cap
or a finite entropy bound uniform in the observation.

At each fixed positive covariance the exact full-phase Student shear
identity applies separately to the two fixed priors. It also applies
with a further fixed common convolution incorporated into those priors.
Integrating the derivative along exp(uJ)A exp(uJ^T) proves DST2;
the width of the interval in DST1 bounds its endpoint difference.
No estimate of an unaveraged derivative follows from bounded values.

The future-source mass formula and Fubini give integral B_s ds
<=(1-eta)L even with arbitrary actual accepted-source history and after
clock averaging. Thus DST5 is linear in the actual source mass, with
no old-mass/time normalization loss. For ell=c h and a shear interval
of length h, its bound is C_c L/h.

The pure-attenuation defect has the exact negative second derivative
written in DST4. Concavity of its perspective gives the stated common
Markov entropy-loss inequality, including changing old output mass.
It says nothing about the sign after adding the actual future prior.

The remaining scope restrictions are necessary: the sheared observation
visits spatial width of order hR, a fixed auxiliary Gaussian contributes
its own current, and eta multiplies both the leading entropy and its
current. The estimate therefore pays a particular bounded-defect face
without supplying the missing fine current or an entropy fraction below
one. No complete target resolution is asserted.
