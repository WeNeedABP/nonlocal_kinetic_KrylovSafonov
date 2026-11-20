# Audit of complete all-mark source freezing on the fixed-core law

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate: `notes/challenge_complete_action_source_freezing_fixed_core.md`, exact blob **7fc8fd2c0988f014e338f2f917caa5243e9ae024** (**CAS34**).

Verdict: **NO_GAP_FOUND in the declared same-carrier action and fresh two-constraint-law scope.** No favorable sign of the constrained action or complete target proof follows.

## Inputs and source conventions

The candidate was read in full. The algebra was rebuilt using SFS34 **a9c9753262eb1293720ed86f525a573c889c582e**, QMT34 **7bf5c6334bb2b4c6e899d802caa505eacb2f694b**, the fully read TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**, and GBC34 **b349493d309a996f9d8be89564b88637489ceec6**. The source and killing checks use the complete FHK34 **7b81965cc5ec5ba73192298b41fda9f6c459033a**, independently audited in **a1eb55f2016535dd18cffdc149b28dcdc77ee1bc**.

Both height features are carried by the same actual live parent. The subrow r is nonnegative and bounded above by that parent's full row q. The immutable label may be retained in the parent, but neither a receiving measure nor a new posterior carrier is substituted for it.

## 1. Exact all-mark difference and its integrable bound

For a single sender/receiver pair, expanding the complete cap remainder gives

    g'phi'-gphi-G'(H)(H'-H)phi
       -g(phi'-phi)
      =(g'-g)(phi'-phi)+D_G(H',H)phi.

This is C3 with its stated signs. Full cap concavity remains inside D_G. The inherited inequality |g'-g|^2<=4D_G is therefore paid by the original full q-birth, and r<=q permits its use on the declared subrow.

Since 0<=T_i<=1 and K_h is a probability kernel, phi_i is bounded. TDP's L1 derivative bound yields

    |phi_i(z+w)-phi_i(z)|<=min(2,C h^(-1/sigma)|w|).

Its squared increment is integrable against the full stable mark measure and costs C/h. Cauchy--Schwarz on the unchanged parent/colour/mark measure gives C5. The tested D_G term is nonnegative, giving C6 after dropping that term only.

The compensated terms in C1 need not separately be absolutely integrable in their first-order unpaired form. C3's product and remainder are absolutely integrable under the displayed birth bound. The candidate correctly estimates that difference rather than asserting a finite total jump rate.

## 2. Uniform integration over auxiliary age

For 0<=delta<=1/4,

    int_e^H (H/h)^delta h^(-1/2)dh<=4 sqrt(H),
    int_e^H (H/h)^delta dh<=4H/3.

Time Cauchy--Schwarz then gives the first term C sqrt(M_* T H B_tot), and direct time integration gives at most 2H B_tot. These estimates are uniform in the fine cutoff e. The original birth B(t) is used once before the age integration; it is not relabelled as an independent source at every h.

## 3. The new killed law really carries the two budgets

FHK's own-height domains are declared before the two-number GST/TGS construction. The common physical row is selected from that actual live pair. The own-height constraint gives the original occupation and height-exit budget on this new law.

For the birth constraint, stopped Dynkin evaluates BOTH features at each path's literal crossing receiver. The deterministic global bound on H_0+H_1 and hence on g_0+g_1 remains valid at that point. The initial own feature tends to one in the first classical limit. The controlled source enters with sign -A_B, exactly as in GBC. Thus C9 retains the crossing birth and proves the stated full cap-birth bound on the newly constructed law.

There is no assertion that the two differently killed components are themselves a common conservative Markov propagation, or that an earlier one-constraint law automatically satisfies the new birth condition.

## 4. Feature-to-passive passage on the fixed band

At a live source of colour I, H_I<M0 gives 1-g_I<=p theta M0. The global height sum bounds the opposite feature by C alpha^p after the declared cap choice. This yields C10 directly on the same live parent; no extra exit mass is required in this comparison.

For a fixed receiver cutoff V, the entire paired small-mark current satisfies the QMT signed-kernel Lipschitz estimate with a finite constant at h>=h0. The second derivative of the observation kernel pays the mark singularity. Bounded receiver shifts are handled by the relative kernel comparison. For |w|>V, bounded tests and bounded features give a separate C V^(-sigma) bound for each full current. Sending V to infinity only after the numerical limsup in C11 keeps the complete physical law and its receiving tails unchanged.

Together with C7 and C9, this proves C12 on the stated p->0, alpha^p->0, d_B->0 passage, with the original classical limit first at fixed finite parameters.

## 5. The original-row and actual-row source pairings remain different

For the full row, direct subtraction gives

    [q receiving action-k G'(H)delta H phi]-Y_q
       =(q-k)G'(H)delta H phi.

Thus C13 has the correct plus sign. GBC's source constraint lacks the moving posterior factor phi. Its aggregate sign does not survive arbitrary insertion of that factor. CAS therefore does not identify the original-k source in PYR with its actual-q source, and does not turn the source-constrained row into PYR's selector.

## Conclusion

CAS proves complete all-mark source freezing with no tail split and no fine-age loss, and makes its fixed-core native passage on a freshly declared law precise. The surviving tested controlled-source term and constrained-selector sign are real additional obligations.
