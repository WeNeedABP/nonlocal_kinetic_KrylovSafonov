# Independent audit of the full-stable capped-power reserve test

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Candidate: FSC28 v1,
notes/product_full_stable_capped_power_gaussian_reserve_test.md,
Git blob 4b8eaa03182ebb940a753563da674428693d82cf.
Verdict: **NO_GAP_FOUND at its explicitly one-time, all-mark diagnostic scope.**
This is a written mathematical audit, not formal verification.

## 1. Exact output and physical-current bookkeeping

The two equal Gaussian color masses have their decision boundary d.y=0. Integrating the active half-space against the source Gaussian gives exactly Phi(d.z/(epsilon|d|)) for the low color, hence Phi(-A) at either source. With each source mass 1/2 the total min-risk is (u_s/delta)^n Phi(-A), without a missing factor two.

For each even physical mark h, the two receiver amplitudes are equal and their nth power is u_s^n c/cbar(h). Their paired backprojection is consequently c u_s^n. The entire q-weighted paired output cost is zero at every h. This is one common q after output integration; it is not an output-dependent selector.

The actual original-PDE time jet gives T u=-L_k u, so the remaining sender tangent is -n c u_s^(n-1)L_k u. With L_k u=k int(u_receiver-u_s)nu for this even receiver field, the stated positive current

    J_n=k n E int[1-(c/cbar(h))^(1/n)]nu(dh)

has the correct sign and normalization. It contains the whole convex power birth, not merely its quadratic approximation.

## 2. Full stable integrability and the heat comparison

The derivative of cbar is nonnegative for h>=0, so c<=cbar<=1/2. The receiver amplitude therefore lies in (0,u_s] at EVERY mark; no large-jump correction has been silently omitted.

For |bh|<=(A+1)^(-1), Taylor's theorem, cancellation of the odd derivative, and phi(A)/Phi(-A)<=C(A+1) give

    log(cbar/c)<=C(A+1)^2 b^2 h^2.

The min of this quadratic upper bound divided by n and the bound one is integrable against the complete |h|^(-1-sigma) measure, for every 0<sigma<2. Splitting at [b(A+1)]^(-1) gives the claimed upper rate C(1+n)[b(A+1)]^sigma.

I differentiated the exact anisotropic Gaussian distance d^T Gamma^(-1)d while varying only Gamma_vv. At Gamma=epsilon^2 Id this gives

    partial_(Gamma_vv)E/E
        =a^2 phi(A)/(2 epsilon^4 A Phi(-A))
        =(b^2/2) A phi(A)/Phi(-A),

as written. For fixed nonzero d the angle b/kappa is fixed. The ratio of the actual full-stable current to kappa^(sigma-2) times the Gaussian heat derivative is therefore at most C_n A^(sigma-2), tending to zero. Adding a fixed defect C kappa^sigma E log(1/E)^theta with theta<1 cannot fix a positive heat fraction, since log(1/E) is quadratic in A to leading order.

The later statement that the positive amplitude time rate is of stable order can also be justified from below: for large A and bh in [1/A,2/A], the Gaussian tail ratio cbar/c is bounded below by 1+c_0>1, uniformly in A. Taylor's second derivative on [-A-2/A,-A+2/A], or the uniform Mills-ratio limit cbar/c -> cosh(s) with s=Abh, gives this bound. Integrating that annulus supplies c_n[bA]^sigma. Thus the future-cap issue is substantive, not just an artifact of an upper estimate.

## 3. Compatibility and limits of the claim

Distinct spatial slices allow one smooth common raw field with the prescribed even velocity profiles and disjoint endpoint supports. Taking the constant buffer smaller than delta-u_s keeps the entire raw field on those slices in [0,1]. A common smooth interpolation and the one-time original-PDE jet are legitimate for this diagnostic.

The candidate correctly retains a genuine decreasing-time barrier source instead of asserting it vanishes. Its stated O(n alpha/delta) example is explicitly conditional on the actual buffer having O(alpha) drift.

Most importantly, FSC does not construct a bounded solution on a fixed future strip. At a near-cap source the positive time rate has order u_s[bA]^sigma. An arbitrarily small remaining slack cannot support that rate for a fixed duration without changing the profile. Thus the result excludes an instantaneous strict heat-Fisher inference from caps and convex birth alone. It does not exclude a time-integrated comparison using the future bounded evolution, nor does it refute the kinetic Hölder target.

No repair is requested. The next mathematical obligation is exactly the native future-strip restriction stated in FSC section 4.
