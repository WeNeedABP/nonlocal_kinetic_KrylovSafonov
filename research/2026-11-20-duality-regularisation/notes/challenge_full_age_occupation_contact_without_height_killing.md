# Full-age contact budgets without killing high heights

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **OHC34**.
Status: exact variant of FHC's full-height source law. It removes
the fixed-height killing and retains only the genuine native-box
source stop. The uniform budget is supplied by HLC's age integration.
A finite-tree or kinetic contact closure is still open.

Complete inputs read: corrected FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82** and its independent
audit **f0a5dc1009c06dc1fda0e1deab75eeaa0c3a7249**; HLC34
**645992ae10a2919df54b5c4b88b09a5caf52d58b**; UNW34
**aee5cd5dae00e0bbf3cce3dd8be775817bd58e06**; FUC34
**c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**; GST34 and
the literal ZBU32 fields. The same FHC coercive addition is used;
no occupation density theorem is invoked.

## O1. Keep high heights live inside the original source box

Let

    F_i=H_i^native+P>=H_i^native>=0

with FHC's fixed smooth nonnegative coercive flight-frame field P,
zero at the two anchors and of growth beta<min(1,sigma). Its
ORIGINAL-k source is bounded, so

    (T+L_k)F_i<=A_hat+epsilon_stage.                (O1)

Fix 0<zeta<1, T_w=H/zeta<T_*, and a positive allowance d.
There is NO own-height exit. Stop the source cohort only at the
first genuine native source-box exit tau_box. The stopped height
retains its actual crossing receiver and is frozen thereafter.

For every finite auxiliary upper bound U>=Lambda+lambda/2,
declare the complete weighted full-height constraint

    int_0^T_* chi(t)sum_i int mu_i^live(t,dz)
                      (L_q-L_k)F_i dt<=d,
    chi=T_*-t.                                     (O2)

The control is first annular; its literal exterior reference
source is included and made smaller than d/2 as in FHC.
At each positive fine age e, optimize the COMPLETE passive
current integrated over the shrinking wedge
Omega_e={0<t<(H-e)/zeta, e<h<H-zeta t}.
The finite-stage scalar law construction is exactly FHC/GST,
now with the simpler component-independent native-box killing.
There is no additional height domain in the path rule.

The live pair is used in both this passive objective and O2.
No conservative post-exit population is substituted into either
one. The true exit sink is retained until it is estimated below.

## O2. Occupation height and original-box exit are uniform in U

The stopped full-height identity gives

    int_0^T_* E F_I(t wedge tau_box,Z_(t wedge tau_box))dt
                  <=A_hat T_*^2/2+d+o_stage(1)=:C_H. (O3)

Initial own-height error is included in o_stage. This is an
aggregate occupation estimate, not a conditional optional-stop
estimate.

At a native box exit before T_w, the coercive P at the actual
crossing receiver is at least c R_j^beta for sufficiently large
box radius R_j. The stopped value remains fixed for at least
T_*-T_w units of time. Therefore

    P(tau_box<=T_w)
            <=C C_H/[(T_*-T_w)R_j^beta].            (O4)

This bound uses the source constraint itself, not an upper-row
moment estimate. It is uniform in the auxiliary U. Thus the
passive entropy exit sink is at most H times O4 and can be paid
by one sufficiently large original box. No receiving point is
truncated in establishing it.

O3 also gives occupation tightness through F_i>=P. It does not
give tightness of rapidly varying velocity paths, a uniform
density, or a bound for arbitrary stopping times.

## O3. HLC supplies the fine face AND full-age bulk

At every live source the chosen height dominates the literal
native one. HLC's classifier therefore applies with the same
native noise and with the tail probability

    Q_m(t)=P(t<tau_box, F_I(t,Z_t)>m).

For m>=max(1,c0) and alpha m sufficiently small,

    M(t,h)<=Q_m(t)+C[h exp(C_1 m)+h^(1+sigma)exp(C_2 m)]. (O5)

Fix a small structural c>0 and use
m(h)=m_base+c log(H/h), with c below both noise-exponent
thresholds. For a finite e require
alpha m(e)<=1/16; this is satisfied by choosing alpha small
after that positive e is declared.

The exact unweighted layer-cake calculation in HLC yields

    Bulk_e=int_(Omega_e) M(t,h)dhdt/h
                           <=C[1+C_H],            (O6)

uniformly in U and e in this regime. Its height term is the
occupation integral O3, not a supremum of E F_I(t). The noise
terms have strictly integrable powers of h.

At the fine face one may first choose any fixed m and then e
small, or use m(e) as above. In either case

    Fine_e=int_0^((H-e)/zeta) M(t,e)dt
       <=C_H/m(e)
           +C T_w[e exp(C_1 m(e))
                    +e^(1+sigma)exp(C_2 m(e))] ->0.          (O7)

The convergence is uniform in U after respecting alpha m(e)<=1/16.
No limit e->0 at one fixed positive alpha beyond that regime is
claimed. Equivalently, choose a sufficiently small structural e
first to pay the desired fixed initial-face margin, then choose
alpha sufficiently small. That e can remain fixed while U varies.

Thus a hard height stop is unnecessary for this complete-age
objective. High heights may occur inside the box; their actual
occupation is priced by O3.

## O4. The same scalar contact budget survives

Use FHC's fixed observer amplitudes lambda_b=lambda/4 and
b=lambda/8, the exact passive wedge, and the original annular
reference k_bar. FUC still gives on the ACTUAL optimized flow

    J_ref,e>=(ell-lambda_b)A_e-C Lambda Bulk_e,
    ell=lambda/2.

The same scalar dual with positive margin d-C_ref>=d/2 gives,
with S_e its nonnegative support integral,

    (ell-b)A_e+(d/2)tau_e+S_e
       +Initial+(1-zeta)Sloping+Shape_e
       <=Fine_e+Sink_e+C Lambda Bulk_e+eta_stage.  (O8)

By O4, O6 and O7,

    A_e+tau_e+S_e<=C,
    int live_mu int |c_e|nu dt<=C,                (O9)

where C is independent of U and the allowed fine age. Once the
initial face is fixed, choose e, alpha and the native box so that
Fine_e+Sink_e is below a fixed fraction of that face. The optimized
complete residual current is then strictly negative as in FHC.

On the controlled annulus,

    int live_mu int (c_e-tau_e b_F)_+nu dt
                                  <=C/(U-Lambda), (O10)
    b_F=chi sum_i r_i delta^2F_i.

Here r_i is the actual live label posterior. It need not be a
pure indicator, since the high-height domains have NOT been
removed. Consequently b_F is a real posterior mixture and cannot
be replaced by a single own-height potential at a phase point
where both labels are present.

All exterior source terms are multiplier-paid because tau_e is
bounded. The source and coefficient annuli are removed in the
same finite-classical ordered sense as FHC.

## O5. What this changes for possible martingale regularization

This version does not kill a proposed finite symmetric-jump tree
merely because an intermediate node has large own height. If all
its finitely many nodes and narrow receiving channels remain
inside the original source box, its literal full-height source
may telescope through those nodes. Its physical duration and
spatial excursion still have to be paid, and the actual observed
posterior may change during the operation.

There are two real prices for dropping the hard core. First,
only occupation tightness remains before the original box is
fixed, not a uniform compact support independent of that box.
Second, the source coefficient is the genuine mixed b_F in O10;
no pure-colour potential is available automatically.

At finite native stages with a fixed source box and positive e,
the height fields are classical and live velocities are bounded.
This is a legitimate setting for a finite operation BEFORE any
large-U or native limiting passage. It does not authorize
substituting an independently frozen posterior, a different
incoming law, or a terminal-only source telescope for an operation
that actually exits the box.

The remaining mathematical task is a lawful common-row
martingale/kinetic regularization that converts O10 into useful
receiving contact or communication. OHC provides a source and
age ledger in which the hard-height-stop obstruction is absent;
it does not supply that missing conversion.

