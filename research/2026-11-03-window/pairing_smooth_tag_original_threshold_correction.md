# Correction: original-threshold multiplier work and continuous U

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: explicit correction/addendum, written after root's independent audit.
This file replaces SRT5's current identification and its proof. It preserves
the valid smooth-tag pair estimate and makes the two threshold gauges separate.

Frozen predecessor:
`pairing_smooth_readout_tag_current_interface.md`,
blob `ec83508452f045877c14faefd25121ab8ac061f7`.

## STC1. The material scope correction

SRT1--4 use the bounded readout threshold

    zeta(t,v)=arctan(v)-kappa(t-s),
    eta_a=(a-zeta)_+,

and its natural generator current. FCW uses the ORIGINAL physical threshold
r, together with the specified RHF local vertical gauge W_L. Those currents
are not identified by an unpriced threshold-coordinate change. In particular
the natural bounded-readout hinge flux is not declared equal to the original
RHF flux.

SRT5 must therefore be read ONLY in the following separate branch: start
directly with FCW's localized original-threshold normal current T_hat_i, its
actual inverse base map G, and its continuous receiving profile U. Multiply
that SAME current by a smooth base field. Nothing from SRT4 changes its
vertical flux, source faces, or threshold gauge.

SRT5's appeal to differentiating a fixed original classical U is withdrawn.
FCW allows the original continuous MRP profile. The proof below needs only
that continuity and the paid weighted current and boundary masses.

## STC2. The horizontal pair lemma also has an original-r version

For completeness, SRT2--3 themselves remain valid with

    chi=1_(v<r),  chi'=1_(w<r),  |r|<=L.

The exact two-component identity is unchanged. Its average-tag term is
controlled by C(v,w) because the straddling interval has length

    |clip_[-L,L](v)-clip_[-L,L](w)|
                  <=(1+L^2)|arctan(v)-arctan(w)|.      (STC1)

Above both endpoints the same bounded arctan-difference factor remains;
the tested threshold length is at most 2L. The tag-difference term is the
same |b-b'||v-w| term. Consequently the arctan-Lipschitz tag bound and the
spatial latent-position commutator proof SRT3--6 apply to the ORIGINAL-r
horizontal current as well, with changed constants C_L.

This is a pair estimate, not an identification of the two vertical gauges.
For a base-only multiplier, the original RHF vertical flux simply acquires
that multiplier; no velocity commutator or new hinge calculation is needed.

## STC3. A normal-current multiplier lemma using only continuous U

Let T be a localized normal vector current in a Euclidean chart, with scalar
boundary sigma=div T. Let u be continuous and bounded on the relevant
compact and let i be constant. Suppose

    E_0=int |u-i|d|T|,
    E_1=int |u-i|d|sigma|                              (STC2)

are paid. For any bounded Lipschitz B with ||B||_infty<=M and Lip(B)<=L_B,
the product T_B=B T is a normal current and

    int |u-i|d|T_B|<=M E_0,
    int |u-i|d|div T_B|<=M E_1+L_B E_0.               (STC3)

Here is a direct proof that avoids assigning derivatives of u. On a slightly
larger compact take smooth mollifications B_n with uniform convergence to B,
sup norm at most M+o(1), and gradient bound L_B+o(1). The classical current
product rule gives

    div(B_n T)=B_n sigma+grad B_n dot T.

The currents B_n T converge in mass to B T. Their boundaries have uniformly
bounded variation and converge distributionally to div(B T). Weak-star
compactness identifies this limit as a finite measure. Weighted variation
lower semicontinuity with the CONTINUOUS nonnegative weight |u-i| yields
STC3. The same argument on relatively compact open subsets gives the local
statement. If needed, extend B from the tested compact with its Lipschitz
constant before mollification and use an exterior cutoff equal to one on
that compact; its derivatives create no face in the retained test region.

Define the work distribution directly by

    W_B=div(u T_B)-u div T_B.

For every Phi in C_c^1 its EXACT defining formula is

    <W_B,Phi>=-int (u-i)grad Phi dot dT_B
                         -int (u-i)Phi d(div T_B).    (STC4)

Therefore

    |<W_B,Phi>|
       <=[M E_1+(M+L_B)E_0] ||Phi||_(C1).            (STC5)

This is all that is needed for work transfer. One may interpret the symbolic
identity W_B=B W through these normal-current products and smooth B_n
approximations, but an undefined multiplication of an arbitrary order-one
distribution by a merely Lipschitz function is not being used as a proof.

## STC4. Application to FCW's unchanged original-RHF current

Take

    T=T_hat_i,  u(y,r)=U(G(y),r),
    B(y,r)=b(G(y)),

where b=b(t,x) is a bounded C1 physical BASE field, independent of velocity
and threshold. The inverse chart G is Lipschitz, so

    M=||b||_infty,
    L_B<=Lip(b)Lip(G).                               (STC6)

The original continuous profile U and the continuous inverse G make u
continuous on each retained compact. FCW9 pays E_0. FCW5's complete source,
death, normalized smooth time-cutoff, spatial-cutoff, and RHF gauge boundary
ledger pays E_1. In particular those are bounds on weighted VARIATION, not
just signed work; the hypotheses of STC3 are exactly available.

Writing kappa=sigma/(2+3sigma), gamma=beta sigma/(beta+sigma), one obtains

    |<W_B,Phi>|
       <=C [M+Lip(b)Lip(G)]
          [C_K h^gamma+Delta^kappa/h+Delta+1/K]
                                                    ||Phi||_(C1). (STC7)

All constants retain FCW's same actual buffered GSL law, fixed ball source,
genuine fidelity deaths, original-row receiving energy, and true POSTvalues.
This multiplier has the exact product-rule boundary. The extra derivative
face is paid by L_B E_0 in STC3; it is not omitted. The original physical
threshold r and original RHF vertical gauge remain unchanged throughout.

If the multiplier is defined first as the genuinely tagged physical
population b(t,X)nu_i and is then commonly observed, STC2/SRT4--6 removes
its horizontal latent-position commutator. Its average-tag commutator is
O(Lip(b)e) times the paid pressure; the clock/density, local transport, and
original RHF vertical commutators are O(Lip(b)e) times their paid local
masses. At fixed parameters these current differences vanish in mass.
The boundary is kept as the full product-rule boundary and converges in
distributions with uniform variation bounds. Thus the same normal-current
limit is B T. Continuous u, rather than a derivative of u, is used to pass
the weighted variation inequalities. No claim that a general Borel history
tag admits this physical multiplier representation is made.

For a positive copy horizon the actual C1 bound of a smooth copy posterior
can be inserted in STC7. If that horizon tends to zero, its derivative cost
must be priced against Delta, h and K. The observation limit is always taken
first for each fixed set of those parameters.

## STC5. What remains unchanged in SRT

The bounded-readout branch SRT1--4 continues to supply the arctan-Lipschitz
mass estimate and its own explicit smooth-tag threshold commutator. A full
receiving-U estimate for a genuinely velocity-dependent tag still needs the
pairing with that commutator boundary. A born flag or nonlinear posterior
age still lacks the required arctan-Lipschitz bound. Neither branch supplies
the original-P/EWR identification or a favorable macroscopic entropy gain.

Root identified the threshold-gauge conflation and the unjustified
classical-U sentence. STC1--4 correct exactly those points while preserving
the frozen predecessor and every valid mass calculation.
