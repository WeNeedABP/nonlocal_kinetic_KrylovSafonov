# The live hinge under a causal observer: exact endpoint regret and a linear outer risk

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **LHE32**, version 1.
Status: exact auxiliary identity, a fine-face parameter extension, and a
pointwise obstruction. The native signed endpoint inequality is OPEN.

## 1. Sources and the unchanged native experiment

Use the ORIGINAL CPB folded law, raw W_j, immutable initial bit, first
own-gray stop, and true box receiving measure of RHI28. The complete
sources read were:

- RHI28, `research/2026-11-17-evening-continuation/notes/receiving_raw_expanded_hinge_native_drift_and_true_exits.md`,
  blob `7b8cb6108da54d0dbe763823c233e2c02f381f58`;
- FGH30, `research/2026-11-18-afternoon-continuation/notes/forecast_native_growing_power_faces_and_dilation_residual.md`,
  blob `e61dc208dbad20ff12859e70775cae676b2cba4b`;
- NPF31, `research/2026-11-18-late-continuation/notes/native_power_law_fine_floor.md`,
  blob `d44cd255e1b42db325046ea44cac471035b684b2`;
- HCE32, `receiving_hardcap_complete_entropy_current_and_faces.md`,
  blob `d81fc9f8e3fec2a53b71ff7ac65a43e5fb45d28b`.

The same unnormalized live population mu_t is used for every prospective
horizon. At a current output y its decision a is held fixed while taking
all physical, source, and age derivatives. Set

    A_a(W)=delta^(-1)dist(W,[a,a+1-delta]),
    a in [-eta,delta+eta],
    ell_a=c_Q A_a^Q,        c_Q=2^(Q-1),       Q>2.

Write k(t,z,w) for the original full folded row, reserving Q for the
loss power. RHI gives the actual linear-hinge drift

    (T+L_k)A_a>=R_a-e_j/delta,       R_a>=0,
    e_j=h_j+O(alpha^2).                                 (LHE1)

Its strict-tail reserves and all genuine receivers remain unchanged.
The raw W_j is not declared a martingale.

For the moment suppose the causal observation K_h has the exact
commutator in HCE1, with endpoint row b_h independent of z:

    [T,K_h*]-partial_h K_h*=-L_(b_h)K_h*.

NQF supplies one such observer. The identity also applies to another
causal observer once its own full-tail generator/commutator and chain
rules have been proved. No inverse-power kernel bound is assumed yet.

## 2. Exact current before any scalar estimate

Define the candidate output costs and the integrated unpowered Bayes risk

    Q_a(t,y,h)=int K_h(y-z)ell_a(W_j(t,z))mu_t(dz),
    B(t,y,h)=min_a Q_a(t,y,h),
    Bcal(t,h)=int B(t,y,h)dy.                           (LHE2)

This is an outer power p=1. Section 5 proves that NPF's native face
and error estimates also work in this case; neither a reference density
nor deterministic output padding is needed.

At a differentiability point of the envelope let a_y be an active
decision. Write K=K_h(y-z), K'=K_h(y-z-D_0w), A=A_(a_y)(W_j(t,z)),
and A' for the ORIGINAL actual receiving value at z+D_0w. Before sinks,
the complete pointwise current integrated in z is

    (partial_t+v_y.grad_x-partial_h)Q_(a_y)
       =c_Q int mu_t(dz){
          K Q A^(Q-1) T A
          +int k [K' A'^Q-K A^Q]nu(dw)
          -A^Q L_(b_h)K } .                           (LHE3)

The displayed transport term is interpreted with the decision frozen;
the envelope theorem gives its usual contribution to B. Equivalent
product notation is the frozen-label phase current, the actual source
`K(T+L_k)ell_a`, its genuine `int k Delta ell_a Delta K`, and the
negative endpoint convolution. None of these four terms can be omitted.

For a finite symmetric mark annulus, substitute the original drift
`T A=(T+L_k)A-L_k A` in LHE3. With r=K'/K, the exact power identity is

    r A'^Q-A^Q-Q A^(Q-1)(A'-A)
       =F_Q(r,A,A')+(Q-1)A^Q[1-r^(-1/(Q-1))],
    F_Q>=0.                                            (LHE4)

After legitimate full-tail passage, LHE1 and LHE4 give the SAME
nonnegative native/Fenchel reserve as FGH23, but the residual dilation
is now the endpoint term

    E_b(t,h)=int dy L_(b_h)[Q_a(t,.,h)](y)|_(a=a_y).
                                                               (LHE5)

If the full original-row kernel estimate

    (Q-1)int k(t,z,w)[r^(-1/(Q-1))-1]nu(dw)<=gamma/h     (LHE6)

holds uniformly with a fixed gamma, the resulting integrated inequality is

    (partial_t-partial_h)Bcal
       >=-gamma Bcal/h+Res-E_b-dS-dD.                 (LHE7)

Here S is the actual RHI source debit and D the one true receiving
measure, with its real finite-removal secants. Res is not spent twice.
Equation LHE6 is NOT known for the unmodified hard-cap kernel and is
not asserted in this note. A proposed tempered or mixed observer needs
its own proof of it. Even if LHE6 is proved, E_b is still present.

## 3. The endpoint is exactly frozen-decision regret

Since b_h is a spatially homogeneous even row and a_y minimizes Q_a(y),
change variables in the incoming part of LHE5 to obtain

    E_b=int b_h(w)nu(dw)int dy
               [Q_(a_(y-D_0w))(y)-Q_(a_y)(y)]>=0.     (LHE8)

This identity is first on a finite annulus. Its nonnegative right side
defines the full endpoint regret by monotone enlargement. It remains
valid for nonunique minimizers after a measurable choice; every bracket
is nonnegative. Its upper finiteness or an appropriate joint cutoff
limit must be retained when a signed complete current is written.

Thus the causal commutator does not remove the live dilation burden.
It identifies that burden as the Bayes regret of shifting a decision
while keeping its observed data fixed. For immutable labels HCE's
complete physical current pays the corresponding endpoint. For a live
raw hinge, the original receiver changes A simultaneously, and that
comparison requires proof.

The interior first-order condition is exactly

    int K A^(Q-1)[1_(W<a)-1_(W>a+1-delta)]mu_t(dz)=0.  (LHE9)

Boundary decisions satisfy the corresponding one-sided condition.
LHE9 contains no endpoint kernel derivative or receiving value. It is
therefore an additional constraint to use in a global proof, not a
license to delete LHE8.

There is a simple scalar warning against such a deletion. At one even
mark pair take a strict left-tail sender A>0 with `A_+=0`, `A_-=2A`.
These values can arise from affine raw W values on that pair without
crossing the fold at 1/2. In particular that pair has both `delta^2 W=0`
and zero fold remainder. Write r_+=K_+/K and r_-=K_-/K. Its normalized
complete jump/endpoint bracket, divided by `K A^Q/2`, is

    k[2^Q r_--2]-b_h[r_++r_--2].                      (LHE10)

For a hard-cap tail, fixed opposite vertical shifts can have r_+
arbitrarily large and r_- arbitrarily small. Indeed a fixed-x vertical
density section has an upper exponential bound with every fixed
exponential rate by the same contour shift. Its logarithmic vertical
derivative must therefore be unbounded along a sequence. HLC's uniform
second log derivative transfers that large first derivative to either
fixed segment, giving the two claimed ratios. The bracket is then very
negative, although the paired raw curvature is zero. A flat opposite-
tail sender with suitably tuned positive mass can satisfy LHE9 at that
one output. Hence neither the paired raw-curvature reserve alone nor
the decision condition alone yields a pointwise, per-mark endpoint
absorption. This is ONLY a local algebraic diagnostic: it is not a
construction satisfying the complete native time-strip, full-mark,
fixed-color-mass, and small-overshoot assumptions. An integrated native
history estimate is not refuted by it.

One must also not change k to k-b_h while leaving LHE1 untouched.
For one mark, after keeping the ORIGINAL linear-A drift, the residual
normalized by K A^Q is

    k[r t^Q-1-Q(t-1)]-b_h(r-1),        t=A'/A.

Its exact infimum over t>=0 is

    k(Q-1)[1-r^(-1/(Q-1))]-b_h(r-1).                 (LHE11)

The second term is genuinely adverse at large r. Alternatively, writing
the physical row as k-b_h leaves the live term `b_h K'(A'^Q-A^Q)`.
These are equivalent accounts of the same missing receiver coupling.

## 4. Exact horizon faces and the new conditional gate

Along h=T-t, if LHE6 and the required integrability hold, LHE7 implies

    h_f^(-gamma)Bcal(T-h_f,h_f)
       >=T^(-gamma)Bcal(0,T)
         +int_0^(T-h_f)(T-t)^(-gamma)[Res-E_b]dt
         -int_0^(T-h_f)(T-t)^(-gamma)(dS+dD).          (LHE12)

Both time endpoints and the one original receiving measure are explicit.
The same true stop is used for every T in a fixed positive interval.
Therefore a sufficient remaining estimate is the actual history bound

    liminf_j int_(T_1)^(T_2)int_0^(T-h_f)
         (T-t)^(-gamma)[Res_j^T-E_(b,j)^T]dt dT
                                                   >=-o_alpha(1).
                                                               (LHE13)

This is a changed, more localized version of the older FGH dilation
gate. It is not proved here. It has not been replaced by a bound on a
different row, a fresh receiver, or a generic fixed-prior energy.

## 5. The NPF polynomial faces also work for outer power one

This elementary extension removes an unnecessary reference/padding
interface while investigating LHE13. Fix any prospective structural
clock exponent gamma>0. Put

    L=log(1/alpha),      Q=max(3,cL),
    delta=D alpha L,    eta=C_M alpha L,
    h_f=alpha^(sigma K),      D=K/4.                  (LHE14)

All fixed constants are chosen before j and alpha. NPF3 gives the same
actual high raw-overshoot moments, including the literal box receivers.
Thus for some omega=omega_(D,M)(c) tending to zero as c tends to zero,

    limsup_j c_Q E Z_*^Q
      +limsup_j c_Q(E Z_*^(2Q))^(1/2)<=C alpha^(-omega).
                                                               (LHE15)

The integrated Bayes risk is finite since `int B<=c_Q E Z_*^Q`.
The coarse good original submasses give NPF8 without taking an outer
power: its lower bound is a fixed positive constant.

At the static fine face keep latent phase `R_kin<=alpha^(-M)` and
normalized noise `|N|<=alpha^(-K/2)`. The ordinary kinetic observer
scales place all good raw inputs at a common output within kinetic
distance C alpha^(K/2). The sharp modulus gives diameter less than
1-delta, so one admissible interval has literal zero loss on all of
them. For the hard-cap observer the independent noise tail is at most
`C exp(-c alpha^(-K/2))`; an observer with another declared stretched
exponential tail gives the corresponding still superpolynomial bound.
Consequently

    limsup_j Bcal^fine
       <=C alpha^(M beta/2-omega)
           +C alpha^(-omega)exp(-c alpha^(-K/2)).      (LHE16)

The source now has first variation exactly one, so the NPF calculation
gives `S<=C alpha^(1-omega)`. All continuous and middle gray receivers
still have literal zero powered loss. The remaining actual opposite
receivers have probability O(alpha); the SAME Cauchy--Schwarz estimate
gives `D<=C alpha^(1/2-omega)`. True box receivers vanish first at fixed
alpha,Q because Q alpha<beta. No output padding or fractional power of
a separately split cohort is used.

Let Wgt=sigma K gamma. Choose K small enough that Wgt<1/4, then M
large enough that M beta/2>2Wgt, and finally c small enough that
`omega<min(Wgt/2,1/8)`. Multiplication by h_f^(-gamma) leaves every
fine/source/receiver exponent positive. This proves simultaneous
feasibility of the p=1 version of NPF's face estimates for ANY fixed
gamma. It does not prove that a proposed observer satisfies LHE6 or
LHE13 with that fixed gamma. A stable-mixture noise contribution, if
introduced, must be added to LHE16 with its actual amplitude and tail;
it is not present in the hard-cap face calculation above.

## 6. Remaining mathematical action

The first-order decision balance, the full nonnegative power remainder,
and the original same-law RHI reserves are now displayed together with
the endpoint they must pay. The immediate task is a global, actual-history
estimate for LHE13, or a concrete observer for which a legitimate joint
estimate implies it. Merely proving a pointwise kernel shift estimate
for the frozen label is insufficient. The unrestricted target remains
unresolved.
