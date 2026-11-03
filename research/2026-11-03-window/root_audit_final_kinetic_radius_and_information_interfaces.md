# Root audit of the final kinetic-radius and information interfaces

Date: 3 November 2026. Auditor: /root.
Status: complete mathematical reconstruction of the scoped results below;
not formal verification and not a complete-target solution.

## KRL: the joint kinetic radius removes the dimension restriction

Read the complete `communication_kinetic_radius_sharp_modulus_lower.md`,
blob `8b43eac7a29746953277599d9d362edb363e58a1`.
The root proposed the kinetic-radius mechanism, and communication wrote
the complete proof; a separate alternative-mechanism audit is also requested.

For q=1+sigma, rho=(|x|^2+(|v|^2+r^2)^q)^(1/(2q)) has
|v|,r<=rho, |x|<=rho^q, bounded first velocity derivative,
second velocity derivative O(1/rho), and spatial derivative
O(rho^(1-q)). This directly pays the previously absent transport:
|v.grad_x F|<=C A(log(e/rho)). Smoothness at each r>0 is exact,
even for noninteger q. Away from the fixed core, the second
velocity derivatives remain uniformly bounded, including v=0.

The regularized far-receiver expansion contains BOTH errors
r^2 |w|^(sigma-2) A and |x|^2 |w|^(sigma-2q) A. Their integrals
from rho are O(A); from rho^a they are respectively bounded by
rho^(2(1-a)) A and rho^(2q(1-a)) A. Symmetric velocity translation
and the true departure term have the recorded bounds. The localized
position bump is essential: outside its spatial support its velocity
generator vanishes, while on its support the receiving tail pays
A(log(e/r))/A(log(e/rho)). The bump's receiving annular values vanish,
but its departure term remains in the full denominator. The argument
retains that term and does not invoke mean zero of the annular sign.

The signed radial stable integral is only O(A), whereas the sign-selected
annulus contributes (L/log L) A(aL+1-a). For c<1/(2|log a|),
G/J<=C(log L)L^(2c|log a|-1) tends to zero. A single fixed core
therefore fits ANY fixed strict ellipticity contrast before r tends
to zero. The row is measurable and increment-even; the actual forcing
is zero in the core and uniformly bounded outside it. The full smooth
exterior profile is specified.

The key new integrability calculation is exact. The kinetic homogeneous
dimension is Q=d(2+sigma), and the additive phase density is bounded
by C t^(-Q/sigma), uniformly over translated initial phases. Splitting
rho_0^(-p) at t^(1/sigma) gives C t^(-p/sigma) for every p<Q.
With p=a sigma and a=1-theta, this pays the full ALL-start Kato
budget B h^theta in EVERY dimension. No velocity-only integrability
condition survives. The endpoint spatial pair has separation r^q;
a fixed bump amplitude dominates the oscillatory background difference.
Thus the claimed squared-logarithmic leading coefficient is sharp
with SLM in all d and sigma, under its explicit extra reference premise.
No smaller-exponent counterexample to the target is obtained.

## BAT/GWT: the source clock and the spatial source are genuine

Read BAT `05940f0e05aa4980508ae862a37c20d92e6c699e` and the complete
GWT `71c5ee4c20b245b733a50c9ddab46e461b3755ba`, including its middle
sections separately after an initial combined-output truncation.
Also read the independent GWT audit
`e0fac92bb27386bd8051f8a10283fc0304e1742c`.

The optional inequality uses the ORIGINAL unclipped martingale and its
true POSTsource values. Its clock may depend on the postmark: each
nonnegative jump weight is known at that posthistory, so conditional
Jensen against terminal error applies. The predictable cap limits
the total clock by n+1. Neither clipping nor terminal velocity
weighting is assigned a martingale property.

GWT's receiving weight is at most one by the original lower row;
its exact integrated intensity is a_R(v). For 2m>=d+sigma,
w_R<=C R^sigma a_R globally. This is why no incoming velocity cutoff
is required. The outgoing ballistic bad set costs at most
C_R(h/r_epsilon)^(2m) directly under the weight. The noise and cap
flags are discarded before division by the classification tolerance.
The slowly growing cap gives log S/[S loglog S] with its exact
saturated sharp-parameter range and constants depending on fixed R.

The fixed weight's bounded logarithmic derivatives and bounded ratios
under the two small receiving shifts are the WPD properties actually
used. They do not give, and the proof does not assert, a global
relative upper bound on Lw/w. The weighted moment tensor has finite
trace at m>=1. Its spatial marginal source is precisely E[I_i Lw_R
 delta_X]dt, with variation O(R^(-sigma)); it is not a finite full-phase
commutator assertion. For bounded initial velocity, the weak-sigma
maximal tail gives deletion mass O(R^(-sigma)). The perspective is
Lipschitz in its two color masses, so this pays every physical and
copy face uniformly in the lower copy floor. The signed source term
has the exact minus sign in the transferred current. Copy heat remains.

## UAW/LCB: absolute physical work with exact scale limitations

Read UAW `dbeb8b1fb521291cdd1421db3d9b79998e3e8dba` completely.
For sigma>1, the original weak-sigma tail implies the genuine
first-moment tail C R^(1-sigma). Splitting only the velocity readout
in its OWN posterior gives R epsilon+R^(1-sigma), minimized at
R=epsilon^(-1/sigma). The natural-floor integral of ell_z^(-1)
is bounded independently of A. The bounded-mark source descendant
calculation uses the PRE original compensator and conditional
unchanged POST-future increment tail; it assumes no independence
of past phase and source age. Genuine killing can only decrease
the positive tail measure. At sigma<=1 this argument is unavailable,
and the separate weighted theorem WNA retains the correct scope.

Read LCB `29af871b558691ec45387ccd7e4bcad5c6adc7ae` completely.
For a linear WIDTH h spatial stable copy, splitting noise intensity
in half gives width 2^(-1/sigma)h. Both risks are those of the same
fixed positive population, so f(S)-f(S+q)>=0 is a genuine spatial
decrement. Cauchy--Schwarz over [S,2S] gives sqrt(qS)f(S), including
truncated final bands. BAT's f(S)<=C log S/(S loglog S) makes the
dyadic sum finite with tail C log S/(sqrt S loglog S). The age-mixture
error sums to O(eta sqrt(S_alpha)). This proves the stated FINITE-band
absolute work result, without assuming a uniform infinite tail at
fixed alpha.

The original kinetic-copy parameter is different: dz equals a fixed
factor times A^(-1/(1+sigma))h^(-1/(1+sigma))dh. This extra weight is
exponential in logarithmic scale and is not paid by the LCB bound.
The alternate directed balance also retains nonnegative copy heat.
Thus neither changing variables nor the absolute physical-work
estimate closes the original EWR upper-bound obligation.

## Mandatory scope companions and outcome

The numerical HMI/NPA/WNA/UAW applications retain 0<=v<=1 and their
original-history scopes. At any physical source atom, the actual
perspective segment along the grouped two-color jump must be used;
a single posterior coefficient is justified only for continuous
source. The required companions are
`pairing_heat_multiplier_weight_scope.md` and
`pairing_information_source_atom_convention.md`.

No gap was found in the specific calculations reconstructed above.
The unrestricted target remains unresolved. The surviving positive
copy heat, or alternatively the signed additive-reference generator
defect, remains the next decisive mathematical obligation.

## Critical-leading envelope refinement checked before publication

Read the complete CKL companion
communication_critical_leading_kato_lower_modulus.md,
f396e154f9bfa550a06532c3067e3e5df8b1e95c. This refinement was
proposed by root and independently derived by communication. With
ell=|log(1-theta)| and u=log L, its logarithmic envelope is
u^2/(2ell)-beta u log u. Shifting L to aL+1-a shifts u by
-ell+O(1/L), hence the logarithmic ratio is
u-beta ell log u+O(1). The resulting full residual/annulus ratio
is O((log L)^(1-beta ell)), which tends to zero for beta>1/ell.
Eventual monotonicity, the derivative bounds, signed primitive and
last-annular-interval lower bound retain the needed constants.
The original kinetic action majorant is unchanged. At physical
distance delta=r^(1+sigma), u=T-log(1+sigma)+o(1), so the lower
exponent is c_theta T^2-beta T log T-O(T), with that O(T) term
explicitly retained. No sharp second-order threshold is inferred.

## Sharp-modulus budget scaling audited

Read MBS communication_sharp_modulus_budget_scaling.md,
afc10840e6353471841f55b8d84a7b72f5b1aa3d, completely. The common
kinetic box has transformed budget B r^(sigma theta), forcing r^sigma H,
and an UPPER bound D=C delta/r^(1+sigma) on normalized distance.
The modulus is increasing at small distances, while its logarithmic
correction decreases as the distance increases. Using D>=delta gives
the coefficient r^(-sigma)M+H, hence C[(1+B^(1/theta))M+H].
Far pairs use boundedness and delta>=c r^(1+sigma). No lower bound
on the actual transformed distance is assumed. If the reference
premise is only up to u_0, choose r_0^sigma<=u_0 exactly as SBC.
This affects only the allowed fixed constants. NO_GAP_FOUND.

## Boundary coefficient in the lower construction

Read BCL alternative_critical_second_order_boundary_lower.md completely;
final title-corrected blob e9da7534758895ceb81801f6cb2f98a58fd83df1.
Root proposed the envelope and separately reconstructed the uniform
constants. The log envelope is u^2/(2ell)-(u log u)/ell-Du. Once
u is sufficiently large compared with D ell, its derivative is
positive and bounded by u/ell, while its second u derivative is
(1-1/u)/ell. The saved cutoff-integral extension is smooth, globally
nondecreasing, equals the exact envelope beyond L_D, and has relative
first/second derivative bounds independent of D after L_D is chosen.
Its constant lower branch preserves the signed primitive bound by
monotone variation; there is no hidden D-dependent oscillatory
primitive in the residual coefficient.

The full ratio is asymptotic to
exp(-D ell-ell/2-1) L/log L. All residual and last-annular-interval
constants are uniform in D; hence choosing D first buys the prescribed
contrast, and shrinking one FIXED core afterwards pays the asymptotic
errors. Unlike CKL, the ratio need not tend to zero. Its sufficiently
small finite bound is exactly what the coefficient correction needs.
All kinetic-radius regularization, transport, bump and true departure
terms remain those of KRL. The joint-density action estimate is unchanged.
At physical distance delta the lower exponent is
c_theta T^2-T log T/ell-C T. No matching second-order upper coefficient
or optimal linear remainder is claimed. The independent communication
audit targets the same final blob. NO_GAP_FOUND in this lower-family scope.
