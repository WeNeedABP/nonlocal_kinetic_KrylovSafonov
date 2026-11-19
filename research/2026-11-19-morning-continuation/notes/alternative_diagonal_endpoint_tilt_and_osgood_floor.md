# Diagonal endpoint tilt and the exact Osgood fine-floor comparison

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **DTC32**, version 1.
Status: proved own-noise calibration, legitimate full-law source
refinement, and scoped failure of a scalar endpoint-only certificate.
No negative conclusion about the combined native current is claimed.

RMO32, blob `7b2db2463e6aa4e2fad6881c1396a8e98f831071`, was read and
independently audited. Its vertical tilt gives a necessary logarithmic
coefficient 1/sigma. A diagonal tilt strengthens that necessary
coefficient to (1+sigma)/sigma. This strict increase matters even for
noise cutoffs approaching their largest admissible scale very slowly.

## 1. Exact diagonal cumulant identity

Use the normalized unweighted hard-cap observer of RMO32, with fixed
admissible intensity t>=T0 and unit cumulant

    C(theta)=int_0^1 int_(|w|<=s^(1/sigma))
       [cosh(theta_x.(s-1)w+theta_v.w)-1]nu(dw) ds.

Let e_1 be any fixed velocity coordinate, and put

    theta_R=(R e_1,R e_1),
    C_diag(R)=C(theta_R),
    F(R)=int_(|u|<=1)[cosh(R u_1)-1]nu(du),
    k=1+sigma,             a_*=sigma/k.

The tilted argument is R s w_1. Scaling w=s^(1/sigma)u gives

    C_diag(R)=int_0^1 s^(-1) F(R s^(k/sigma))ds
             =a_* int_0^R F(y)dy/y,
    R C_diag'(R)=a_* F(R).                           (DTC1)

All integrands are nonnegative and finite. The lower endpoint in
the last integral is harmless because F(y)=O(y^2) near zero.
This is an exact identity in every velocity dimension.

The elementary cap bounds already proved in RMO give

    F(R) asymp exp(R)R^(-(d+1)/2),
    C_diag(R) asymp F(R)/R,
    C_diag'(R) asymp F(R)/R.                          (DTC2)

In particular C_diag/F tends to zero. If z_R=t grad C(theta_R),
its saddlepoint rate is

    I_R=theta_R.z_R-t C(theta_R)
       =t[a_* F(R)-C_diag(R)],
    I_R/(t F(R))->a_*.                               (DTC3)

The projection x_1+v_1 equals t C_diag'(R). Also |z_R|<=C t F(R)/R.
The latter follows directly from the same cap integral: away from
the caps the exponential is smaller; on them the phase jump norm
is bounded and the age interval has length of order 1/R. Near zero,
the differentiated integrand has its sine/hyperbolic-sine cancellation.
Thus |z_R| is of order I_R/R.

## 2. The endpoint variable has the larger sharp lower coefficient

Let J=L_b p_t/p_t as in RMO. Its exact scaling/transport identity is

    J(z)=-d(1+2/sigma)
      -[(1+1/sigma)x+v].grad_x log p_t(z)
      -(v/sigma).grad_v log p_t(z).                 (DTC4)

At z_R the HLS Fourier formula gives
grad log p_t(z_R)=-theta_R+O(1), uniformly in R. Substitution into
DTC4 gives

    J(z_R)= (k/sigma)R(x_R,1+v_R,1)+O(|z_R|+1)
           =(k/sigma)t R C_diag'(R)+O(|z_R|+1)
           =t F(R)+o(t F(R)).                       (DTC5)

Consequently

                  I_R/J(z_R)->sigma/(1+sigma).      (DTC6)

No derivative of the saddlepoint map is used in this calculation.

Take a phase ball E_R of radius 1/R about z_R. The HLS upper/lower
Fourier bounds and the bound ||D2 C(theta_R)||<=C exp(CR) give

    log P_(p_t)(E_R)=-I_R+O(R),
    sup_(z in E_R)|J(z)-J(z_R)|=o(I_R).              (DTC7)

For the first line the fixed positive lower Hessian bound controls
the upper density, while its exponential upper norm controls the
lower density. HLC bounds the change of log density across E_R by
O(1); its volume costs only O(log R). For the second line differentiate
DTC4 and use the bounded log Hessian and score of size O(R) on this
ball. The resulting variation is O(1+|z_R|/R)=o(I_R).

It follows in particular that

    E_(p_t) exp(eta J_+)=infinity
                for every eta>sigma/(1+sigma).       (DTC8)

Indeed the contribution of E_R tends to infinity. More precisely,
take the bounded nonnegative weight ell_R=1_(E_R), of mean B_R.
Then

    E ell_R J_+ / [B_R log(1/B_R)] -> (1+sigma)/sigma.
                                                               (DTC9)

Thus a generic bound for all such weights of the form

    E ell J_+ <= gamma B log(1/B)+O(B)

must have gamma>=(1+sigma)/sigma. The same necessary bound applies
to deductions based only on a uniform Ls norm, since these indicator
weights have Ls norm at most one. The coefficient is not claimed
optimal over all tilts, and these weights are not asserted to be
native optimized hinge losses.

## 3. Full CPB source tolerance and optional gray stopping

For this part the complete CPB v2 source, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, and RHI28, blob
`7b8cb6108da54d0dbe763823c233e2c02f381f58`, were reread.

CPB chooses epsilon(t)=alpha^2/(1+t)^2 in its displayed selector,
but its pointwise scalar algebra and fixed-profile law construction
permit ANY strictly positive deterministic continuous epsilon_alpha(t).
The row remains continuous at every nonzero mark, even, and within
the same fixed ellipticity interval. The exact extra fold source is

    eta_alpha(t)=(Lambda/4) epsilon_alpha(t)
                              int min(|w|^2,1)nu(dw). (DTC10)

Construct the corresponding actual fixed-stage law anew. Its full
source, stable moments, true-box exits and original raw range estimates
follow by the same proof. This is not an occupation transfer from a
previous selector. The source in every RHI hinge is then
e_j=h_j+eta_alpha, rather than an intrinsic unavoidable alpha^2.
CMM's actual first variation prices it by

                  (2Q/delta) int e_j(t)dt.           (DTC11)

At fixed alpha,Q,delta one may make the positive selector tolerance
as small as a concrete new comparison requires; the classical
residual and literal box receivers still vanish first as j tends
to infinity. The remaining O(alpha) native height/fidelity budget
comes also from the range envelope and is not erased by this change.

Likewise, the raw hinge source in RHI is valid everywhere before the
true box exit. Its proof does not require first-own-gray killing.
One may therefore run the full CPB population with ONLY its true
box stop and retain the same raw hinge source. The AHB range and
moment inputs are upper-row path estimates and still apply. There
are then no gray removal receipts. These are legitimate changes to
the declared experiment, not reasons to omit an existing receipt
while keeping a stopped population.

These source freedoms do not change the noise comparison below,
which already fails for an ideal source-free scalar inequality.

## 4. The exact fine-scale constraint from the original modulus

Let h_f tend to zero and write H=log(1/h_f). A standard NPF/LHE
fine-face certificate retains a normalized noise ball |N|<=R_f.
At a common output the original kinetic diameter of the retained
latent inputs is at most C h_f^(1/sigma)R_f. The sharp modulus
places their raw values in one interval of width 1-delta only when

    (1+C_0 alpha)[C h_f^(1/sigma)R_f]^alpha
                                      <1-delta,     (DTC12)

after the fixed-alpha classical error is removed. In particular,

    log R_f <= H/sigma
       +[log(1-delta)-log(1+C_0 alpha)]/alpha-log C,
    R_f <= C' h_f^(-1/sigma) exp(-delta/alpha).       (DTC13)

This retains the actual delta/alpha loss; it cannot be ignored when
the floor is moved. Even without requiring the physical noise radius
to vanish, DTC13 gives R_f<=C' h_f^(-1/sigma).

The same hard-cap own-noise law has the upper tail certificate
exp[-c R_f log(3+R_f)]. Its radial tail also has a matching lower
bound up to constants for all large radii: choose R so
t C_diag'(R)=2r. Strict convexity makes this choice possible for
every large r. Then R is of order log r, the ball E_R lies outside
the phase ball of radius r, and I_R<=C r log r. DTC7 yields

    P_(p_t)(|N|>r)>=exp[-C r log(3+r)].               (DTC14)

Thus the probability term used by this noise-discard certificate
does not have an unrecorded faster exponential scale.

## 5. Comparison with the scalar Osgood lower bound

Even grant zero adverse source, no gray sinks, and a fixed positive
coarse risk. A hypothetical scalar inequality along h=T-t,

    dB/dt >= -(gamma/h)B log(C/B),

gives only B_f>=C exp[-A h_f^(-gamma)] for a fixed A>0. Any
endpoint-only use of the generic weight estimate must allow
gamma>=(1+sigma)/sigma by DTC9. For every noise radius allowed
by DTC13,

    R_f log(3+R_f) / h_f^(-gamma)
       <=C h_f^(gamma-1/sigma)[1+log(1/h_f)] ->0.    (DTC15)

There is a strict power gap even at the smallest forced gamma.
Taking R_f just below h_f^(-1/sigma), with logarithmic or slower
corrections, cannot remove it. The logarithm of the available
bad-noise certificate is too small to establish a fine upper bound
below that Osgood lower scale. A prefactor already bounded below
by a fixed positive constant in the chosen dominating estimate
cannot repair this exponent comparison.

This is a statement about the stated certificate: the actual optimized
risk is NOT bounded below by the bad-noise probability. Its loss might
be much smaller on far outputs, but proving that would use additional
optimizer/native structure which the generic discarded-noise estimate
does not contain.

The bad-phase cutoff cannot improve this noise term. If its radius is
exp(P_alpha), the actual AHB range requires a decision enlargement of
order alpha(1+P_alpha)exp(alpha P_alpha); that enlargement must still
satisfy RHI's small decision-range condition. Native moment orders
must also retain Q alpha below their stable ceiling. Allowing such
alpha-dependent choices may improve the phase term, but leaves DTC15
unchanged. Decreasing the freely chosen selector source likewise
does not alter DTC15.

Finally, a full current proof would still have to pay its complete
original stable-mark physical term; the hard-cap endpoint estimate
alone does not supply the missing full-tail inverse-power inequality.
The next substantive interface is joint compensation by the actual
positive native/power reserve or a proved smaller loss on the large
endpoint outputs. Neither is excluded by this scalar calibration.
