# A necessary original-clock cost for a new ballistic Fourier bias

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete auxiliary test-function estimate; audit requested.
Unlike a sufficient Doeblin equilibration time, this is a necessary
clock budget for a specified new Fourier coefficient. It does not
exclude writing that coefficient before its resonant interval.

## FNI1. Exact actual-law amplitude bound

Let an existing scalar kinetic law have `X'=-V` and an original
increment-even kernel bounded above by `Lambda |w|^(-1-sigma)`,
sigma in (0,2). It may depend arbitrarily on time and full phase.
Fix T,epsilon>0 and an integer vector q=(k,l). Define the bounded test

    phi_q(r,x,v)=exp(i[(k+l)x+(r(k+l)-Tl)v]/epsilon),
    a_q(r)=[r(k+l)-Tl]/epsilon.

Its physical transport derivative vanishes exactly. Evenness cancels
the sine integral, and therefore

    L_K phi_q=-c_K(r,x,v,a_q(r)) phi_q,
    0<=c_K<=Lambda c_sigma |a_q(r)|^sigma,
    c_sigma=integral_R(1-cos z)|z|^(-1-sigma)dz<infinity.

The actual martingale problem gives, for any deterministic s<t,

    |E phi_q(t,X_t,V_t)-E phi_q(s,X_s,V_s)|
                    <=Lambda c_sigma integral_s^t |a_q(r)|^sigma dr.
                                                               (FNI1.1)

In particular the change of the MAGNITUDE of this coefficient obeys
the same bound. Arbitrary deterministic phase offsets do not evade it.
This applies separately to any label-conditioned initial population
under its actual original law. No scalar Markov projection, density
regularity, phase independence, or coefficient derivative is used.

The smooth bounded time-dependent test is justified by localization:
the transport derivative cancels before estimating, the jump generator
is bounded by the displayed deterministic integrable function, and
endpoint values have modulus one. The usual stopped smooth-test formula
passes to the original nonexplosive law by dominated convergence.
For the repository's full-activity finite-remainder laws this argument
is literal. No new rough-process existence assertion is made.

## FNI2. A true new Riesz digit requires positive clock

Use the fixed torus variables `(U,W)=((X+rV)/epsilon,
(X-(T-r)V)/epsilon)` only to describe endpoint laws. Suppose at age s
one phase law is within delta in TV of a finite strongly lacunary
vector Riesz product

    p_old(z)=product_j[1±eta cos(q_j dot z+theta_j)],
    |q_j|>4 sum_(i<j)|q_i|,  0<eta<=1/4.

Let q be nonzero and NOT equal to plus or minus any old fundamental
vector q_j. Unique Fourier representation implies that its old
coefficient is zero, or is a product of at least two factors eta/2.
Consequently

    |E phi_q(s)|<=(eta/2)^2+2delta.

Suppose at age t the actual law is within delta of another strongly
lacunary product having q as a fundamental digit of amplitude eta.
Then `|E phi_q(t)|>=eta/2-2delta`. If `delta<=eta/32`, (FNI1.1) yields

    integral_s^t |a_q(r)|^sigma dr>=c_sigma,Lambda eta.   (FNI2.1)

No product approximation is required at intermediate ages. The
original coefficient may use all available correlated or lift-cell
information while writing; the upper bound on the actual test generator
still enforces this necessary amount of Fourier innovation.

If the proposed new vector was already an old fundamental digit, this
conclusion is not asserted: relabeling an existing strong Fourier mode
need not create new bias. Higher products of old digits have amplitude
at most `(eta/2)^2`, and are covered by the displayed argument.

## FNI3. Near-resonance consequence and its exact limitation

If k+l is nonzero, put `r_q=Tl/(k+l)`. If a write interval has length
at most h and lies within distance h of r_q, then

    integral |a_q(r)|^sigma dr
                        <=(|k+l|/epsilon)^sigma h^(1+sigma).

Thus creating the new bias in FNI2 inside that interval requires

    h>=c eta^(1/(1+sigma))
                           (epsilon/|k+l|)^(sigma/(1+sigma)).        (FNI3.1)

For k+l=0 and q nonzero, the coefficient is constant and the necessary
duration is instead `h>=c eta (epsilon/(T|l|))^sigma`.

This distinguishes necessary innovation time from the earlier sufficient
mixing scale in XVW. It does not prohibit creating a future resonant
mode while its velocity coefficient is still large, using information
retained in other phase variables. It also gives no blanket minimum
duration for a refresh that merely reuses existing fundamental modes.
Combining this exact clock with a complete correlated handoff analysis
is still an open obligation; no target resolution is inferred.
