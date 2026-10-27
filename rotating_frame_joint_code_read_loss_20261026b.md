# Equal-window rotating frames cannot preserve an axial joint product code after a short write

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: this extends the jointly reconstructed JRC reset mechanism. The child noticed that adjacent equal-window frames are integer torus automorphisms and that the product family's exact Haar difference-angle marginal closes the otherwise weak small-window case.
Status: proved specified-architecture write/read loss. This is not a theorem for all correlated full-phase codes or the complete target.

Inputs: `correlated_joint_riesz_code_reset_obstruction_20261026b.md`, frozen `d857d21084d4e31646cac5f35e153e2a8e6352ae` (JRC), and `moving_resonance_riesz_reset_budget_20261026b.md`, frozen `1ce481fe745790989402bd066086f72cf08ea47b` (MRR1's universal reset-TV ledger).

## RFJ1. Actual geometry and one fixed quotient through all refreshes

Two actual full-kernel scalar kinetic laws start at arbitrary positions with the SAME deterministic velocity v0 at physical age zero. They use one original even stable-comparable kernel, with all microscopic jumps retained. Allow an arbitrary write of duration S>=0. Divide a subsequent read of duration T>0 into J equal windows of length tau=T/J, with endpoints `r_j=S+j tau`. Fix ONE spatial scale a>0 for these windows.

On window j use the local free-frame phases

    U_j(r)=[X_r+(r-r_j)V_r]/a mod2pi,
    W_j(r)=[X_r-(r_(j+1)-r)V_r]/a mod2pi.           (RFJ1.1)

Their adjacent-coordinate change is

    (U_(j+1),W_(j+1))=(W_j,2W_j-U_j).              (RFJ1.2)

This integer matrix has determinant one. More explicitly, relative to the first frame,

    (U_j,W_j)=A_j(U_0,W_0),
    A_j=[[1-j,j],[-j,j+1]],   det A_j=1.            (RFJ1.3)

It is an invertible Haar-preserving map of the SAME two-torus. Thus changing window frames does not restore hidden real-lift information or change torus TV distance.

Assume that during each window the original read kernel is periodic jointly in its current local phases and admits the actual finite-reset construction. This is equivalent to periodicity on the fixed first-frame quotient because A_j is an integer automorphism. Hence the global UNSTOPPED projected read process is one common phase-Markov evolution. Write dynamics before S may be arbitrary within the actual full-kernel class. No physical exit/killing is imposed during the quotient argument.

Let D(r) be the TV distance of its two label-conditioned phase laws. Suppose the final read phase remains almost perfectly decodable:

    D(S+T)>=1-e.                                   (RFJ1.4)

During the central third of EVERY window, assume for almost every age that the actual local phase priors are within delta TV of the paired axial-digit products JRC1.3. Fix `0<eta<=1/4`, impose the same strong integer lacunarity, and require the least frequency at least n_*. Arrays, phases and digit counts may change arbitrarily often at finitely many deterministic ages; no switch-count bound is used. Both label signs use the same paired family at each age.

Put `q=C eta/n_*+2delta`, with the structural constant from JRC. Assume

    delta<1/2,       e+q<=1/2.                     (RFJ1.5)

Then

    e>=c T/(S+T),                                 (RFJ1.6)

where c depends only on sigma and the original stable bounds. In particular a read much longer than its write cannot preserve near-perfect decoding in this architecture, regardless of J.

The conclusion concerns the common torus phase decoder. The unwrapped physical lift cells may retain additional information and are not identified with that decoder.

## RFJ2. All central thirds pay one common original reset budget

In every window take the original uniform velocity-increment component on `[P,2P]`, with

    P=2pi a/tau,
    gamma=lambda 2^(-1-sigma) P^(-sigma).           (RFJ2.1)

Because a and tau are fixed, this is the SAME physical reset component throughout the read. In the local window coordinates its phase direction is exactly JRC's direction with theta=(r-r_j)/tau. On that window's central third, JRC3 gives reset-pair TV at most q. The integer coordinate changes preserve both Haar and TV, so this bound also holds for the fixed reference quotient.

Let C be the union of those central thirds; its total length is T/3. The full phase distance D is nonincreasing, and the reset distance D_R never exceeds D. MRR1's integrated ledger therefore gives

    e>=D(S)-D(S+T)
      >=gamma integral_C [D(r)-D_R(r)]dr
      >=gamma (T/3)(1-e-q).

Under (RFJ1.5),

    gamma T<=6e.                                  (RFJ2.2)

This allows arbitrary exits, re-entry and recovery relative to any particular decoder set. It does not use a branch-residence event. Nor does it charge a new information cost at a window switch: the switch is an invertible coordinate change.

Taken alone, (RFJ2.2) becomes weak if tau/a is very small. The next argument shows that such small tau/a is incompatible with the product-prior assumption for an actual law started from a deterministic velocity.

## RFJ3. The exact Haar difference angle supplies the missing lower bound

For every axial product in JRC1.3, the projection `U-W mod2pi` is exactly Haar. Indeed its nonzero Fourier coefficients would be modes `(k,-k)`. Strong lacunarity and the rule that each digit is assigned to at most one coordinate exclude every such nonzero mode, just as they exclude `(k,k)`.

In the physical local frame,

    U_j-W_j=tau V_r/a mod2pi.                      (RFJ3.1)

Hence the approximation assumption at any admitted central age makes the actual law of this angle delta-close to Haar, for either population.

Apply the full stable maximal estimate on the ENTIRE elapsed interval `[0,S+T]`. A structural A can be chosen so that, with `R=A(S+T)^(1/sigma)`,

    P_i(sup_(r<=S+T)|V_r-v0|>R)<=1/4.              (RFJ3.2)

If `(tau/a)R<=pi/4`, then at every deterministic age the angle in (RFJ3.1) lies, with probability at least 3/4, in an arc centered at `(tau/a)v0` of Haar mass at most 1/4. Its TV distance from Haar is therefore at least 1/2, contradicting delta<1/2 at an admitted central age. Such ages exist because the central union has positive measure and approximation holds almost everywhere. Thus

    tau/a>pi/(4A)(S+T)^(-1/sigma),
    gamma(S+T)>=c_0>0.                             (RFJ3.3)

The center of the arc may wrap around the circle; its Haar mass bound is unchanged. No initial spatial condition or velocity moment beyond the common deterministic starting velocity is used.

Combining (RFJ2.2) and (RFJ3.3) proves (RFJ1.6).

## RFJ4. Concrete near-product terminal consequence

If the terminal local phase priors also satisfy the paired-product approximation with at least N_* digits, one may take the terminal error parameter to be

    e=2(1-eta^2)/(eta^2 N_*)+2delta.

Whenever n_* and N_* are sufficiently large and delta small enough for (RFJ1.5), the preceding theorem forces

    1/(eta^2 N_*)+delta>=c T/(S+T).                (RFJ4.1)

Consequently a finite repeated cycle with these equal-window rotating axial-product priors cannot have a vanishing error after a short write and a fixed-length read, even if the frame and its frequency arrays are refreshed arbitrarily quickly. This is an actual full-kernel, no-residence obstruction for this specific correlated family.

## RFJ5. Arbitrarily oriented vector products on each local window

The same write/read conclusion extends to the vector Riesz products of MRR3. On window j suppose the two actual local priors, during its central third, are delta-close to

    p_±(r,z)=product_(i=1)^N [1±eta cos(q_i dot z+phi_i(r))],

where the nonzero integer vectors obey `|q_i|>4 sum_(h<i)|q_h|` and `|q_1|>=n_*>4`. Orientations may be chosen arbitrarily anew AT EACH WINDOW BOUNDARY. Within a window the vectors stay fixed; phases may vary measurably. Keep the same fixed a, tau, common quotient, original reset component, and actual global unstopped Markov construction.

Apply MRR's time-averaged multiplier estimate separately in each local window, with its own normalized age theta. It gives

    integral_(local central third) ||R_r p_±(r)-1||_2^2 dr
                              <=C tau eta^2/n_*.

Summing over all J windows yields `C T eta^2/n_*`, with NO factor J beyond `J tau=T`. L2-to-L1 and Cauchy--Schwarz therefore bound the average reset-pair TV on the central union by

    q_bar=2delta+C eta/sqrt(n_*).

The integrated ledger in RFJ2 still applies, now using this average bound. If `e+q_bar<=1/2`, it gives `gamma T<=6e`.

For the confinement step, exact Haar difference marginal is unnecessary. Every nonzero Fourier mode of a strongly lacunary vector product has norm at least `3n_*/4>sqrt(2)`. Consequently its Fourier coefficient at `(1,-1)` is ZERO, and the actual delta-close prior satisfies

    |E exp(i tau V_r/a)|<=2delta.                 (RFJ5.1)

Use the same R as in (RFJ3.2). If `(tau/a)R<=pi/6`, then

    Re E exp(i(tau/a)(V_r-v0))
       >=(3/4)cos(pi/6)-1/4>0.39.

This contradicts (RFJ5.1), for example when `delta<=1/16`. Hence again `gamma(S+T)>=c_0`, and

    e>=c T/(S+T).                                 (RFJ5.2)

If the terminal local priors are also paired vector products with at least N_* digits up to delta error, one may take `e=4/(eta^2N_*)+2delta`, as in MRR4. Thus the same quantitative lower bound on `1/(eta^2N_*)+delta` follows. This permits an arbitrary new strongly lacunary orientation array at every window boundary without a window-count penalty; orientation changes WITHIN a window are not silently included.

## RFJ6. Exact limitations

The two versions use reset erasure and a low-frequency difference-angle restriction of their specified product families. Other correlated laws may fail either property. Both versions also use fixed a and equal tau, so all frame changes are integer automorphisms of one quotient and one physical reset rate is available. Arbitrary changing scales or noninteger coordinate changes can reveal lift-cell information and are not covered. Nonperiodic read coefficients, physical exits, general path-dependent records, and arbitrary full-state decoders are not silently included.

The original target and unrestricted correlated relay remain open. The result closes the small-window escape for the stated rotating axial-product and per-window fixed-orientation vector-product architectures.
