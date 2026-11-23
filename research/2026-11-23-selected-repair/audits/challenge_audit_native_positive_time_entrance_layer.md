# Independent audit of the native positive-time entrance allocation

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Identifier: **audit NEL37**.

Exact source: `../notes/potential_native_positive_time_entrance_layer.md`,
Git blob **aaf2a107b6a6aaaf07b53644377deb28b9217e5c**.
The complete note was read. The auditor has also read the complete GMC37,
BRH37, VSL37, NPR37 and DGI37 sources named there; BRH, VSL and DGI were
previously independently audited by this auditor. No source edits were
made. The actual coarse-entrance interface is inherited with the precise
simultaneous/common-calendar qualification in NEL section 4.

## Verdict

**NO GAP FOUND** in the stated allocation of a fixed short initial
calendar interval before applying positive-elapsed-time polynomial
support. This proves no improved estimate on the later critical mean.

## Reconstructed checks

GMC's subcritical estimate with cutoff `kappa|w|<=p^(-1/2)` integrates
`p kappa^2 |w|^2 exp(C p kappa^2|w|^2)` to
`C p^(sigma/2) kappa^sigma`. The exact negative-power mass bound pays
the complementary tail at the same scale. The retained full BRH floor
is the same one in this decomposition; E1 does not allocate it twice.

The exact deterministic covariance is
`Gamma=pA int_t^T (T-s)^(2/sigma-1)L_sL_s^T ds`.
For the kinetic two-by-two block, put `a=2/sigma`; the rescaled matrix
has entries `1/(a+2),1/(a+1),1/a`. Direct inversion at `(1,1)` gives
`2(a+1)=2+4/sigma`. This checks both E4 and the literal covariance
current `-(pA/2)tau^(2/sigma-1)V_L`.

The ratio of the BRH positive coefficient
`a_floor c_res p^beta kappa^(sigma-2)` to that copy coefficient is a
fixed positive multiple of `A^(-beta)`. A sufficiently small fixed A
therefore pays the complete deterministic copy. Its rough debit is
exactly `p^beta kappa^sigma=K_sigma^beta A^(-beta)/tau`, independent
of p and of native field derivative bounds. The smaller BRH defect
is absorbed into this debit, with no missing small-p factor.

For `t_0<=T/2`, the time integral is
`log[T/(T-t_0)]<=2t_0/T`. The actual VSL scalar forcing and baseline
variation still cost `O(alpha/H+eta)` on the fixed calendar interval;
the note retains them. The choices alpha, A, H, native field accuracy,
fine age and then a fixed positive `t_0` can make these and the short
layer debit prescribed fractions of the positive coarse gap. All are
fixed before p. Subsequent large positive-time support constants may
depend on `t_0`; they cause no circular small-p choice here.

The process is not restarted at `t_0`: its current prior is the literal
same law evolved from the verified coarse calendar. This is essential
to applying PBO to its actual elapsed history, and is stated correctly.
Different cohort entrance times are expressly left subject to their
verified common coarse interface.

## Remaining scope

This audit does not replace the long-age critical mean by E5. Integrating
that nonvanishing rough clock over the later interval would not yield the
desired closing estimate. The actual source constraint, critical paired
means, receiver resources and final contradiction still require their
separate estimates. No regularity theorem is promoted by this audit.
