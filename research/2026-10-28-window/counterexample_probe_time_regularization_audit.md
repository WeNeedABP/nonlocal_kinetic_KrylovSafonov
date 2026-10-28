# Independent audit of measurable-time endpoint regularization

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in TET2--TET5, with the exact classical-sequence
scope of TET1 and TPC. This does not assert pointwise viscosity stability
under weak-star convergence of measurable time coefficients.

Frozen candidate: `reset_trace_time_endpoint_temporal_regularization.md`,
`0b71b3f2134add1cac7d8e35c89989ad786207f9`.
The auditor authored TPC, frozen
`370cfc709fa12e2b428d088f91da293e5870ca27`; its separate independent audit
is assigned to `/root/reset_trace`. Thus this note independently audits
the NEW temporal regularization and constrained construction, not the
auditor's own phase-envelope proof. FMA/SBA were reconstructed separately
in `counterexample_probe_sliding_log_square_audit.md` and
`counterexample_probe_sparse_annulus_adversarial_audit.md`.

## 1. Finite-measure coefficient commutator

For 0<sigma<2 the measure

    mu_2(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw

is finite at both zero and infinity. Extend l,a,b outside a bounded
outer time interval by the same constant lambda. Then l-lambda and
b-lambda belong to L1(time;L1(mu_2)), so ordinary Banach-valued L1
translation continuity applies.

At fixed phase smoothing, both one-sided functions have a common
second-difference bound C_J(1 wedge |w|^2). The displayed E_h(t)
therefore controls the entire endpoint-change error, including all
small and large increments. For fixed h it is continuous: translate
the mollifier in L1 and use continuity of l_h,b_h in L1(mu_2), with
the bounded endpoint norms as dominators. Inserting the defining
average for l_h and applying the norm triangle inequality bounds
its integrated contribution by the supremum of time-translation
differences at shifts at most 2h. That supremum tends to zero.
The same proof applies to b. This is an L1_t result, and no uniform
pointwise time modulus has been silently assumed.

## 2. Separate temporal nonlinear defect

After temporal convolution, compare the extremal of the averaged
function to the average of the old extremals in TWO steps. First fix
the averaged endpoint pair at the new time. The concave lower
integrand has a nonnegative Jensen defect; the convex upper one has
the opposite sign. Both absolute defects are bounded by a constant
times the averaged integral of

    |delta_w U(tau,z)-delta_w U(t,z)|.

For |w|<1, use the second-difference integral formula and uniform time
continuity of D_v^2 U on the compact receiving neighborhood. For
1<=|w|<=R use time continuity of U on the larger receiving compact.
For |w|>R use boundedness and R^(-sigma). Hence the nonlinear defect
is uniformly small at each FIXED phase smoothing. The coefficient
replacement in the second step is bounded by E_h, already controlled
in L1_t. Temporal convolution commutes exactly with T.

The convolved functions are smooth, and the averaged endpoint kernels
have uniformly bounded time derivatives at fixed h. The resulting
operators are continuous, so the convolved distribution inequalities
hold pointwise. A smooth nonnegative majorant d_j of
epsilon_j+eta_h+E_h can be chosen with integral tending to zero.
Subtracting its time primitive from the upper-inequality function,
and adding it to the lower-inequality function, removes the residual
EXACTLY. The primitive is small in sup norm. Time-only corrections
have zero velocity second difference, so no new nonlocal term occurs.

This order is essential: a uniform-in-time coefficient commutator
need not be small, but its integrated correction is sufficient for
the ordered-barrier construction.

## 3. Exact averaged interval and classical realization

The compact phase patch and strict barrier separation are the same
audited TVA/FMA construction; small affine time corrections pay the
patch residual without changing the intended source bound H. The
fixed interval for this construction is [l_h(t,w),b_h(t,w)].

The full additive baseline uses l_h(t,w) down to zero. Its deterministic
time-dependent Poisson construction gives independent increments and
zero symmetric truncation drift. In moving coordinates its evolution
is convolution with characteristic multiplier

    exp[-int_s^t psi_(l_h(r,.))(eta-r xi)dr].

It is positive and contractive, commutes with phase derivatives, and
is strongly continuous on BUC by the uniform stable upper bound.
Only the nonlinear gap b_h-l_h is cut off near zero. The exact selector
is l_h plus that gap times a number in [0,1]; at most one of the
two regularized positive-part selectors is nonzero. Consequently it
stays inside the AVERAGED interval at every increment. There is no
claim that it remains inside the original unaveraged time interval.

At fixed temporal width the endpoint time derivatives are uniformly
bounded in w. The finite nonlinear measure gives the required
Lipschitz estimate, while derivative induction acts on smooth receiving
functions rather than on the measurable increment coefficient.
Compact barrier jets and stable upper bounds give the same velocity
tail majorants as FMA. These are precisely the properties required
for its capped Picard equation, barrier comparison, inactive cap and
classical time equation. I found no new regularity premise hidden in
the deterministic time dependence.

## 4. Uniform reference budget and final scope

Averaging preserves order, evenness and the original ellipticity.
With a_h the averaged reference, vector Jensen gives

    (a_h-l_h)^2+(b_h-a_h)^2
       <=rho_h*[(a-l)^2+(b-a)^2].

Tonelli preserves the uniform GLOBAL logarithmic square budget D.
Every realizing coefficient therefore equals the rank-one Hilbert
factor a_h(t,w), of norm product at most Lambda, plus a remainder
of the same bounded budget. EDH explicitly permits this time dependence.
Its constants are independent of the temporal smoothing width, so
the classical estimates pass to the compact uniform limit.

For STF growing profiles the bounded localization is taken at each
fixed radius first; its source debit is C R^(alpha-sigma). After
kinetic scaling, the EDH estimate gains R^(-gamma) against the
R^alpha norm/source factor, and alpha<gamma closes equal-time
Liouville. Increment dilation preserves the global logarithmic budget,
and time reparametrization preserves its essential supremum.

The result applies to limits furnished by TPC's ORIGINAL classical
sequence. It is not a general theorem that an arbitrary pointwise
viscosity representative with measurable time endpoints admits this
approximation. Endpoints depending on position or velocity are also
outside the statement. Within the written scope, the new temporal
regularization and realization arguments reconstruct without a gap.
