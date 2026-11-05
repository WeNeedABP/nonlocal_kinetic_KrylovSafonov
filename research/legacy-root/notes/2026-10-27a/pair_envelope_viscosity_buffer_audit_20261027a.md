# Independent audit of the pair-envelope viscosity passage and characteristic buffer

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.

Candidate: `pair_envelope_viscosity_characteristic_buffer_20261027a.md`,
Git blob `3c8a492517eef127b7e3f14539b0da44920cbb48`.
Read supporting BPE at `48b7bb1090ac068801d65b11144560f5bb9f058e` and
TRC at `2d24c74775559c122ae5a6a56065a4d7b00a1d0d`.
TVA and ELC had already been separately reconstructed by this reviewer.

Verdict: **NO_GAP_FOUND in VCB1--VCB4 and the elementary scaling
calculation in VCB5**, with the explicit geometric hypotheses retained.
This review does not re-audit the external ordinary parabolic point
estimate cited in BPE3. Its application in VCB5 is conditional on that
stated source interface. No target Holder conclusion is asserted.

## Receiving compacts and absence of a sharp approximant requirement

TRC follows from the audited TVA choices. The cutoff may include both
an independently prescribed receiving compact K and the good equation
neighborhood. Uniform convergence of the one-sided envelopes and their
mollifications needs only continuity of u on that compact; the one-sided
JSR residual is used solely on the good neighborhood. The global source
correction is unrestricted outside that neighborhood. Its support need
not equal the phase cutoff support. Thus the two-sided trap remains
valid on K without extending the equation assumption there.

Exhausting receiving compacts gives local uniform convergence on the
continuity strip with a common global bound. Splitting at a finite
receiving radius and then sending that radius to infinity proves the
claimed stable-weight tail convergence. No uniform derivative bound or
preserved Holder seminorm has been used.

For VCB1, take the same fixed compact spatial-pair set D for every
approximant. The maximum over D is continuous under uniform convergence
on the corresponding compact receiving set. At a limiting contact
strictly above the floor, the exact sharp inequality for u puts every
boundary competitor a fixed positive distance below that contact.
Its compact approximation error tends to zero, so the approximant's
winning pair is interior for all sufficiently large indices.

The all-jump comparison is then purely definitional: holding that
winning x,y fixed, the envelope at every new pair of receiving
velocities is at least the corresponding frozen-pair expression.
No sharp inequality for the approximants at those distant velocities
is needed. Their common global bounds and nonnegative costs give a
common tail majorant for the floored envelopes.

At a strict upper test, use the test on a fixed small joint-jump ball
and the actual envelope outside it. The local smooth part and the
finite annular part converge, while the remote tails are uniformly
small. The explicit Pucci integrand is Lipschitz in the second
difference. Thus the viscosity inequality passes. At the floor, the
constant branch supplies the inequality directly. If the lower bound
on the profile gauge is imposed only at active winners, compactness
gives the same bound with a harmless factor loss at approximating
winners above the floor; the simpler condition |v-u|>=c_0 avoids even
that step.

## Clipping, caps, and the time-lag cost

Applying the same nondecreasing 1-Lipschitz scalar clipping map to both
inputs preserves their one-sided sharp comparison with a nonnegative
cost. If a<=b, the clipped difference is nonpositive; if a>b, it is
at most a-b. This verifies the precise sign claim.

On each fixed time/spatial patch, polynomial growth with alpha<sigma
permits a clipping height C R^alpha that leaves |v|<=2R unchanged.
At bounded receiving centers, the altered tail contributes at most
C integral_R^infinity r^(alpha-sigma-1)dr. The bound is uniform for
alpha<=alpha_0<sigma. The same calculation applies to viscosity patches
because the input is unchanged on a whole local receiving neighborhood.

After first applying bounded-input TRC, the clipped envelopes themselves
all lie in the common interval [-alpha B/2,0]. This is what allows the
second clipping-radius limit in the joint-velocity tails. The two limits
are correctly separated in VCB2.

The cap treatment uses only negative common times. A point in the later
half of a translated backward cylinder can approach the designated time
zero contact by continuity, and the usual point estimate can then be
passed as its end time tends to zero. No future profile is required.

For a fixed lag tau, the central kinetic coordinate is exactly
x-y-tau(v+u)/2. Differentiating under the common transport gives v-u,
and the lag is constant under common time differentiation. At unit
gauge, the normalized lag, relative velocity and central position all
range over a compact set; the local jets of the alpha power are
O(alpha). A possible receiving-fibre zero occurs only at zero lag.
Its logarithmic singularity is integrable in the transverse difference
velocity variables; pushing the isotropic pair measure onto their
difference gives the ordinary d-dimensional stable weight. The far
logarithmic tails are integrable uniformly below alpha_0<sigma. This
justifies the stated cost bound, including nonzero common velocities.

## Moving characteristic buffer and its tails

Writing theta=t-t_0, the cutoff psi_0(x-theta v,y-theta u) satisfies
(partial_t+v D_x+u D_y)psi=0 exactly. A joint velocity jump h changes
the two arguments by -theta h. The centered difference is bounded by
the minimum of the local Hessian bound C theta^2|h|^2 and the bounded
tail value. Splitting the radial stable integral at the crossover gives
C|theta|^sigma; a cutoff on spatial scale r_x contributes r_x^(-sigma).

The contact algebra therefore leaves alpha B L_J psi, with no buffer
transport derivative. The sign in VCB4.5 is correct. Above the floor,
sharp comparison forces psi_0<1/2, confining active winners. On a bounded
time/pair-velocity cylinder these all lie in one fixed compact spatial
set. A local original equation must include that set; the stated margin
TR is sufficient when the terminal cutoff region already lies inside
the equation region with that margin.

For a viscosity proof one can proceed on fixed expanding spatial-pair
compacts. At bounded receiving states, all active winners are eventually
interior. For all jumps the frozen physical x,y remain competitors in
the fixed compact; if one instead describes the moving outer region,
competitors excluded where psi>=1 are already below the floor. Passing
the compact exhaustion is safe because each exact-input floored
envelope stays in [-alpha B/2,0], and at any fixed bounded receiving
state the active compact eventually contains every winner. A bounded
moving support is therefore sufficient; no uncontrolled far-velocity
equation region is introduced.

## Scope of the short-time conclusion

Integrating the source bound over an ordinary time length T produces
alpha T+alpha B T^(1+sigma)r_x^(-sigma), as written. After dividing by
the superlevel threshold eta alpha B, this gives the stated point-
estimate scale. It does not reach a remote order-1/T velocity region
with a uniform probability. A joint stable jump to a 2d-dimensional
window of radius r_x/T at that distance has integrated intensity of
order T^(1+sigma)r_x^(2d). Comparing that with the accumulated buffer
term indeed loses r_x^(-(2d+sigma)); shortening time alone does not
remove that loss.

The final remaining obligations in the candidate are correctly
retained: different pair velocities may select different physical
spatial winners, and the one-sided envelope inequality does not itself
identify those winners with the original two pure fibres.
