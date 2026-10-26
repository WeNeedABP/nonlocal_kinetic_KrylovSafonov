# A fast-flight constraint on alpha-dependent projective wells

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary necessary condition, self-checked;
separate audit pending.

Complete relevant inputs read: KP1, KP6, KP7 and KP15 from
`coupling_probe.md`, frozen `db4951cee5f2ffa7472a29b1d9e44834702d4ba1`;
CT1--3 from `coupling_tail.md`, frozen
`07a958a9a0716191b46dc0605526fd3804ea91a1`; complete IF1--4 from
`inward_flight_contraction_20261025.md`, frozen
`a5cb5357fb073a0c5698306bf3f33a0cc3aa69bf`; and complete VCB frozen
`696f29855ce355822144db395fcabe466c2f6e41`.

This checks a specific attempted extension of VCB by an exponent-dependent
broad inward well. It does not rule out all homogeneous costs or prove a
global coupling theorem. Unlike IF's contraction for a particular cost,
the estimate below is a necessary lower bound for ANY nonnegative cost
that already has the stated global stopped-supermartingale property.

## FHC1. Every original marginal pair has a fast inward flight event

Work in dimension one with backward positions Y'=-(V0-V1)=-W. Both
full original marginal increment kernels are even and bounded above
by Lambda |w|^(-1-sigma), with zero drift under symmetric truncation
and no continuous martingale part. The joint coupling may be arbitrary;
its difference-jump measure need not be even.

For each marginal, large-jump counting and the compensated small-jump
Doob estimate give

    P(sup_(s<=t)|Vi(s)-Vi(0)|>a)<=C_sigma Lambda t a^(-sigma).

This is the actual predictable-kernel estimate already used in WRT2;
it does not require independent increments. A union bound therefore
gives

    P(sup_(s<=t)|W(s)-W(0)|>a)<=C0 t a^(-sigma).       (FHC1.1)

The estimate uses the two marginal truncations, so it does not incorrectly
assign zero drift or evenness to the difference process.

Put m=1+sigma and start at

    Y0=r^m>0,    W0=C r>0,    0<epsilon<=1/2.

Set t*=r^sigma/[(1-epsilon)C]. On the event that W stays within
epsilon C r of W0 throughout [0,t*], the continuous position reaches
zero by t*, and at its first crossing theta,

    W_theta >=(1-epsilon) C r.

By FHC1.1 this event has probability at least

    [1-C1 epsilon^(-sigma) C^(-1-sigma)]_+.          (FHC1.2)

The same estimate can impose the individual marginal increment bounds
epsilon C r/2, with a changed structural constant. For a local admitted
physical domain, choose r sufficiently small after fixing C and epsilon;
the latter event then also keeps the two paths in a fixed compact
interior region until this crossing. Its time is O(r^sigma/C), and all
triggering jumps in other paths are retained at the chosen stop.

## FHC2. Necessary profile lower bound

Let a continuous nonnegative homogeneous cost F have velocity-axis value

    F(0,W)=|W|^beta,    0<beta<=1,    beta<sigma.

Define psi(z)=F(1,-z). Positive kinetic homogeneity gives, for Y>0,

    F(Y,W)=Y^(beta/m) psi(-W/Y^(1/m)).

The minus sign makes an inward backward flight correspond to a negative
profile angle, matching KP's forward-transport convention. Only this
positive-Y branch is used; reflection symmetry of F is not assumed.
Assume that
under the proposed original-marginal coupling, F(Y,W) has the valid
stopped-supermartingale property through the relevant domain, including
crossing Y=0 and retaining exit overshoots. This is a hypothesis, not an
inference from VCB's local cone inequality.

Stop at the first position crossing, time t*, or the admitted domain
exit, whichever comes first. On the event in FHC1, the first alternative
occurs and the terminal cost is at least [(1-epsilon) C r]^beta.
On the complement the cost is nonnegative. The supermartingale
inequality therefore forces

    psi(-C) >= C^beta (1-epsilon)^beta
                   [1-C1 epsilon^(-sigma) C^(-1-sigma)]_+. (FHC2.1)

This condition holds for every admissible original coupling, even when
it uses nonsymmetric finite channels. The only probabilistic input was
the full original marginal upper bound. A different common positive
normalization of the axis cost can be divided out first.

## FHC3. Optimized consequence and the rejected scaling

For 0<epsilon<=1/2 and 0<beta<=1,

    (1-epsilon)^beta >= 1-2 beta epsilon.

Choose epsilon=D beta^(-1/(1+sigma))/C with fixed structural D>0.
For C>=2D beta^(-1/(1+sigma)), FHC2.1 gives, after increasing a
structural constant C2,

    psi(-C)/C^beta
       >= 1-C2 beta^(sigma/(1+sigma))/C.             (FHC3.1)

If the right side is negative the statement is automatic from positivity;
otherwise it follows by multiplying the two nonnegative factors in
FHC2.1 and discarding their favorable product.

In particular, for C comparable to beta^(-1/sigma) as beta decreases
to zero, the right side tends to one, with error

    O(beta^(sigma/(1+sigma)+1/sigma)).

Thus a proposed family with its well at that inward scale and relative
depth psi(-C)/C^beta=O(beta^kappa), kappa>0, cannot enjoy the assumed
global supermartingale property. A fast almost deterministic inward
flight would recover nearly the whole velocity-axis cost before noise
has a substantial chance to help.

This rejects the specific suggested broad deep-well scaling. It does
not conflict with the local VCB capture result, which is stopped upon
leaving its cone, or IF's contraction on a shorter inward block for a
different cost. Shallow wells, different angular scales, and costs without
the assumed stopped property remain outside this rejection. The global
compact-angle problem and the exact Holder target remain unresolved.
