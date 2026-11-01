# Independent audit of the focal rational-observation construction

Date: 2026-11-02, within the fixed 2026-11-01 research window.
Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_focal_rational_observation_singularity.md`, Git blob
`64374337335f37075681c1b2b87dc42261a7c4b9`.

**Verdict: PASS for the transformation and observation conclusions.**
The substantive AVS1 existence/singularity input is used exactly as
stated in FRO1. Its frozen source blob is identified there and was
retrieved and checked by the parent; it is not present in this auditor's
filesystem, so this audit does not claim a fresh reconstruction of AVS.
Conditional on that already audited input, no further existence or
singularity assumption is needed for FRO2--4.

## 1. Time change, stochastic integral, and physical characteristics

On `[0,T]`, `a(s)=tau-s` lies between two positive constants. The map
`A(s)=integral_0^s a(u)^sigma du` is a C1 increasing bijection with
derivative bounded above and below. The time-changed Y has compensator

    a(s)^sigma kappa(Y_(s-),z)|z|^(-1-sigma)dz ds.

The deterministic integrand `1/a` is bounded and C1, so its integral
against the cadlag semimartingale Y is defined at every stable order;
no first absolute moment of the stable law is being assumed.
Since `a'=-1`, the semimartingale product rule gives

    d(a V)=a dV+V da=dY-V ds,
    dX=d(Y-aV)=V ds.

There is no jump of X and no continuous martingale is introduced.
Writing `z=a(s)w` in the jump compensator yields

    a^sigma |a w|^(-1-sigma) a dw
                         =|w|^(-1-sigma)dw.

Thus the physical row is exactly
`kappa(X_s+a(s)V_(s-),a(s)w)` with the ORIGINAL bounds lambda and Lambda.
When converting truncations, the possible drift correction is an
integral of

    w[1_(|w|<=1)-1_(|a(s)w|<=1)]

against the even transformed row. It is supported on a finite annulus
away from zero and is odd, hence is zero. This verifies zero symmetric
truncation drift, rather than assuming scaling preserves it automatically.

The initial map `(Y_0,V_0)->(Y_0-tau V_0,V_0)` is invertible with unit
Jacobian. Independent smooth compact densities therefore give the claimed
smooth compact joint initial law.

## 2. Pullback of the singular occupation carrier

Let N_W be AVS's null Borel carrier in `(r,y)`. Its pullback
`N={(s,y):(A(s),y) in N_W}` is Borel and Lebesgue-null because A and its
inverse have bounded derivatives on the interval. The same change of
variables transfers the full occupation property from W to Y.
Only interior times are needed; an exceptional initial time has zero
occupation mass.

For the observed phase carrier, the map

    (s,x,v)->(s,y=x+a(s)v,v)

has unit Jacobian. Fubini on bounded v boxes and then exhaustion show
that the inverse image of N is null in `ds dx dv`. Since the focal
coordinate equals Y on every path, it carries the entire observed
interior occupation.

## 3. The fixed terminal shear is the same actual kinetic law

With U independent of the whole original construction,

    Xbar=X-aU,       Vbar=V+U

satisfy `dXbar=(V+U)ds=Vbar ds` and
`Xbar+a Vbar=X+a V=Y`. The velocity jumps are unchanged. Independence
allows U to be included in the initial filtration without changing the
original compensator. Evaluating FRO2 at the observed state gives the
same focal coordinate and therefore the same row. Thus this is an actual
law of the same coefficient, not merely a static singular observation.

Its singular occupation persists on every stated positive interior
interval separated from the focus. This is a full-phase statement about
the terminal-shear observation, not a claim of singular spatial occupation.

## 4. Current vertical observation has the contrasting density

Conditioning on the entire Y path leaves V_0 and U independent with
their original densities. With `I_s` and `F_s` as in the candidate,

    (V_0,U)->(X_s,V_s+U)
       =(F_s-a V_0,V_0+I_s+U)

has Jacobian of modulus a. Its inverse gives precisely FRO6. Integrating
its gamma power with `dx dv=a dV_0 dU` yields

    a^(1-gamma) ||h||_gamma^gamma ||p_R||_gamma^gamma.

Jensen transfers this bound to the unconditional density for every finite
gamma at least one, uniformly because `a>=tau-T>0`. In fact its conditional
density is bounded by `(tau-T)^(-1)||h||_infinity||p_R||_infinity`, so the
same unconditional L-infinity bound holds.

The original spatial marginal similarly has conditional density
`a^(-1)h((F_s-x)/a)`; differentiating h proves the stated uniform bounds
for every spatial derivative. No differentiability of the singular Y law
is used.

## 5. Exact implication

The construction verifies that changing the CURRENT rational observation
to a transport-compatible terminal shear can destroy full absolute-power
regularity, even when the current observation is uniformly bounded and
the physical row retains its original lower and upper stable constants.
It therefore blocks that observation substitution unless its change is
paid explicitly. It neither contradicts a spatial occupation theorem
nor the inherited focal backward Holder result.
