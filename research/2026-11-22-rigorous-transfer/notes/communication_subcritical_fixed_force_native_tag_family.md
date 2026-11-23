# Fixed subcritical forces preserve the native tag, with a quantified variance price

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **SFA35**.
Status: **written auxiliary extension; independent audit requested**.

This extracts a different limit from the already audited CGA35 ledger.
It is useful below order one: a fixed small nonzero acceleration still
preserves the native maximal tag and all unweighted source resources.
The normalized reset variance has a structural nonzero price. It can
subsequently be made small by decreasing the acceleration bound.
No spatial communication or fine-field transfer is concluded.

Exact input: `communication_contact_gradient_and_paid_acceleration.md`,
`f5d7476a4eaffe760601f826a8ef57947b5ecd3d`, with independent audit
`../audits/contact_audit_contact_gradient_and_paid_acceleration.md`,
`2eb1fbc0c14d6cad23499efb632ebac0c9381aac`. All original-source,
receiving, genuine-contact, true-exit and fixed-classical-stage conventions
are inherited literally. In particular this changes the auxiliary law;
it does not identify an acceleration with the original even jump row.

## 1. Fix the force first, then take the native limit

Fix `0<sigma<1`, a finite horizon T, and a force bound `0<B<=B_*`.
Let C be the fixed CGA contact-gradient constant enlarged for its squared
field calculation, and let eta=lambda/2. Choose

    ell=(16 C B/eta)^(1/(1-sigma)),
    p_sigma=(2-sigma)/(1-sigma)>2.                    (SF1)

Decrease B_* so that this annulus is inside any desired fixed classical
receiving enlargement. The permitted source construction must contain
that enlargement. The first CGA absorption then has a fixed margin:

    C B ell^(sigma-1)=eta/16.

Take `q_f=alpha^r`, `l=c_log log(1/alpha)` and `q_0=q_f exp(-l)`
with `r>0`, `c_log>0`, and `r+c_log<1`. Let `v_q=l/T`.
For every fixed B the second absorption `C B/ell<=v_q/8` holds
eventually. In particular the possibly large number B/ell is fixed
before alpha tends to zero; no uniform onset in B is claimed.

Choose the finite receiving radius, classical stage and finite mesh in
the exact CGA order. Pay their displayed errors by numbers tending to
zero. If the initial native deficit is `D0=O(alpha)`, CGA11 gives

    limsup_(alpha->0) E_CGA <= C T B ell
                            <=C_sigma T B^p_sigma.   (SF2)

The constant also depends on the fixed structural row bounds. This is
the conclusion missing from a statement that only records regimes in
which the entire normalized budget tends to zero.

The finite controlled law is still literal: after each contact reset,
choose a predictable vector of magnitude at most B and hold it fixed
until the next deterministic mesh time. The stable motion conditional
on that post-reset history has its ordinary smooth positive-age density.
An arbitrary unconstructed Borel-drift SDE is not being invoked.

## 2. The actual conclusions on this same stopped law

Let tau be the original true source/time stop, and let the sum include
all performed contact resets, including an exiting receiver. CGA10 and
SF2 imply

    limsup E sum |Delta V|^2 <= C_sigma T B^p_sigma,
    limsup E int_0^tau (B_G+N)/q <= C_sigma T B^p_sigma. (SF3)

Every limsup here and below is in the native limit at this fixed B,T.
The retained logarithmic damping gives a stronger positive-curvature
conclusion:

    E int_0^tau P/q ->0,                            (SF4)

because CGA13 bounds it by `C T^beta(E_CGA/v_q)^gamma` plus the
already paid errors. The normalized vertical-gradient and absolute
material budgets remain bounded for fixed B. Explicitly their CGA14
bound has finite limsup at most

    C[ell T+ell^(sigma-1) T B^p_sigma]
       <=C_sigma T B^(1/(1-sigma)).                 (SF5)

Here the term `E_CGA/(ell v_q)` vanishes first. The exponent identity
`p_sigma-1=1/(1-sigma)` proves the final bound. The acceleration's
normalized action is consequently at most `C T B^p_sigma` in limsup.
The absolute material identity in CGA Section 6 then bounds the
normalized `|YG|` action by a constant times `T B^p_sigma`, using
SF3--4 and the paid acceleration term. It is not necessary to use the
larger unmultiplied gradient bound for that material conclusion.

Since `q<=q_f` and `q_f->0`, every corresponding UNWEIGHTED expected
resource tends to zero for this fixed nonzero B:

    E int_0^tau [B_G+P+N+|YG|+|L_k G|] ->0,
    E int_0^tau Gamma_k(G) ->0,
    E sum |G(after)-G(before)|^2 ->0.                (SF6)

The full original energy uses `Gamma_k(G)<=4 B_G`; all its original
receivers remain present. For the reset feature squares, use the
already audited CGA squared-field ledger with the factor-two absorption
margin. Its normalized right side is bounded by the same fixed-parameter
budget, so multiplying by q_f proves the last limit. No tiny-mark
energy is inferred solely from a fixed annulus.

For every fixed zeta>0 the own maximal tag satisfies

    P(sup_(t<=tau)(1-G(t,Z_t))>=zeta)
                      <=q_f E_CGA/zeta ->0.         (SF7)

This includes actual physical exits. Any complementary-field use still
requires the exact inherited region where the product/majority bound is
valid. The controller has not been given permission to discard an exit.

## 3. A deterministic steering calculation and its precise limitation

There is a useful geometric scale comparison, stated only where the
native source box legally contains the following fixed experiment.
Take two deterministic starting phases `(x_0,v_*)`, `(x_1,v_*)` with
the same velocity, and put D=x_0-x_1. First use forward kinetic drift
`dX=V dt`; the opposite sign is obtained by reversing the acceleration
sign in the displacement calculation. Let `|D|>0`, and choose

    T=(2|D|/B)^(1/2).

Give cohort zero acceleration `-2D/T^2` on the first half and
`+2D/T^2` on the second half. Give cohort one the opposite controls.
Each force has magnitude B. Include the midpoint in the deterministic
contact mesh. The two UNRESET constant-stable references, coupled with
the same stable driver, then have exactly equal phase at T: the relative
velocity returns to zero, and the relative position changes by -D.
These controls depend only on the initial pair and clock, not on future
noise or the other path's later state.

Run the two actual controlled contact laws with this same stable driver
and ordinary adapted reset randomizers. Continue a frozen stopped law
only for the algebraic comparison if needed; any assertion about native
fields still stops at its actual tau. Before common survival is lost,
the difference from each unreset reference is the propagated reset
martingale. Doob and Cauchy--Schwarz give

    E sup |V-V_ref|^2 <=C E sum |Delta V|^2,
    E sup |X-X_ref|^2 <=C T^2 E sum |Delta V|^2.     (SF8)

For a fully algebraic terminal comparison one may retain the stable
reference and prescribed deterministic control after a physical stop,
and merely stop making contact resets. This continuation is not used
in any source or feature claim. It makes SF8 valid on the whole
probability space with the same performed-reset sum.

The two controlled terminal phases consequently obey

    limsup E |V_0(T)-V_1(T)|^2 <=C T B^p_sigma,
    limsup E |X_0(T)-X_1(T)|^2 <=C T^3 B^p_sigma.   (SF9)

For bounded initial separation these are respectively of orders
`B^(p_sigma-1/2)` and `B^(p_sigma-3/2)`. Both tend to zero in the
SUBSEQUENT limit B->0, since p_sigma>2. If a common-survival conclusion
is needed, choose at each fixed B a source box containing a high-probability
reference tube; then retain the true-exit probabilities explicitly.
Availability of such a source box is a premise of this comparison, not
a change to the exact target domain.

This does not identify the native field on the close endpoints.
The native limit is taken before B->0, and a changing fine field can
still separate weakly close laws. Nor does SF9 assert spatial total
variation, a density bound, or exact matching of the actual contact
phases. Its value is the explicit all-order family of paid controlled
native experiments and the superquadratic small-force variance price.

## 4. Limit order and next obligation

For each fixed B,T and native alpha: fix the source/receiving domain,
choose the required classical stage and tail radius, then choose a
sufficiently fine finite mesh. Only afterwards take alpha->0. The
small-force limit is subsequent and independent. The allowed controls
remain constant on each finite mesh interval throughout.

Above order one CGA already gives a vanishing normalized variance for
every fixed B; at order one it does so for its fixed small-force range.
SF1--9 fill the weaker but useful fixed-force conclusion below order
one. A complete proof still requires an actual strong comparison or a
source-specific communication principle. This note supplies neither,
and does not contradict the existing bounded-acceleration tracker or
the contact-decoder countertests.

