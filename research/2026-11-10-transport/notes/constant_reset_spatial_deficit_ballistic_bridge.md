# Constant reset, squared spatial deficits, and a conditional ballistic bridge

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: SBB.
Status: **new auxiliary estimates and a conditional communication criterion;
no spatial semiconcavity estimate or target resolution is claimed**.

The fixed research deadline remains 2026-11-10 14:34:19 UTC. This note
tests the precise CPB/GSR improvement requested during this window. It
keeps the actual common continuation and every later physical jump.

## 1. Sources, law, and the particular improvement being tested

The following complete statements and, where listed, their audits were read:

- CPB v2, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- QBT, `../../2026-11-05-native-overlap/notes/krylov_actual_ballistic_own_field_transfer.md`,
  blob `1101a0e34f1aec3e404473161c344fb617a7ed24`, and its root audit,
  blob `254fe32b01d4ce3c824a257f54124244e3a6efbb`.
- RTC, `../../2026-11-08-endpoint-communication/notes/raw_tsc_cohort_decoder_and_copy_current_gate.md`,
  blob `63823e2abd360d50e506a018ab3124928fd72626`, and its scalar audit,
  blob `cb8bdba0f5221bc36066de803f5848c192ceefc9`.
- GSR, `natural_ground_state_constant_reset_and_native_transfer.md`,
  frozen candidate blob `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`.
  GSR has been assigned an independent audit. The argument below states
  explicitly which GSR interfaces it uses.

Write sigma=2s, m=d+sigma, and use a fixed finite physical horizon H
with a strict future buffer. The GSR law has physical paths X'=V,
one common continuation independent of the immutable tag I, and a
genuine constant-rate reset channel

    a_* r_*(v')dv',    r_*(v')=c_*<v'>^(-2m).          (SBB1)

The exact normalization of r_* is immaterial. Its positive structural
rate a_* is not sent to infinity in this note. The remaining jumps are
all retained. The transformed path law has a bounded likelihood relative
to the original actual product cohort on [0,H]. Its uniform moment of
some order p>1 gives a fixed compact spatial capture at reset births.

CPB supplies the same original classical field W_j and clipped phase
estimator f_j=clip(W_j), on the same original folded law, with native
defect D_j=C alpha+o_j(1) on this fixed horizon. Its stopped clipped
semimartingale F_j has

    sup_t E|F_j(t)-I| + E TV(B_j^F) + E[M_j^F]_H
                                                   <= C D_j. (SBB2)

Here and below true exits and their receiving values are retained.
The extra un-stopped phase error is denoted e_j=P(tau_j<=H); it tends
to zero at fixed alpha. All same-path nonnegative quantities in SBB2
transfer by the bounded GSR likelihood. Set delta_j=D_j+e_j.

No semiconcavity or derivative norm uniform in j is part of CPB.

## 2. A native squared spatial deficit, with a fixed complementary gap

Define the common deterministic spatial field

    m_j(t,x)=int r_*(v') f_j(t,x,v')dv',
    U_(j,i)(t,x)=|m_j(t,x)-i|^2,       i=0,1.          (SBB3)

Both U_i lie in [0,1], and pointwise

    U_0+U_1=m_j^2+(1-m_j)^2 >= 1/2.                  (SBB4)

Their native integrated error on the actual transformed law is

    E^kappa int_0^H U_(j,I)(t,X_t)dt <= C delta_j.   (SBB5)

Here is the receiving-prior argument, rather than an unjustified use
of phase fidelity at a new receiver. Before the true exit,

    |f_j(t,X_t,v')-I|^2
      <=2|f_j(t,X_t,v')-f_j(t,Z_(t-))|^2
                       +2|f_j(t,Z_(t-))-I|^2.

Integrating the first term against the genuine reset compensator is
the expected sum of squared reset jumps of F_j. It is bounded by the
full clipped jump bracket in SBB2, including the possible exit jump.
The second term is paid by the original phase fidelity and bounded
likelihood. After exit the integrand is at most one; its integrated
reset rate is at most a_* H e_j times the likelihood constant. Divide
by the fixed positive a_*, then use Jensen in v'. This proves SBB5.

This argument gives O(delta_j) for the SQUARED deficit. A direct
L1 error for m_j follows only as O(sqrt(delta_j)) from this argument.
Neither a receiving-prior density bound nor unchanged posteriors is
being presumed.

## 3. Uniform small-age trajectory control survives the natural transform

The original row is increment-even and stable bounded. The natural
transform has jump row

    k^kappa(v,w)=q(v,w) kappa(v+w)/kappa(v).

For |w|<=1 its ratio is bounded above and below uniformly in v, and
its odd part is O(|w|). Its entire |w|>1 jump rate is uniformly bounded.
For a truncation radius r<=1, the drift of the process with marks
larger than r deleted is

    b_r^kappa(v)
      = int_(|w|<=r) w q(v,w)[kappa(v+w)/kappa(v)-1]nu(dw),
    |b_r^kappa| <= C r^(2-sigma).                    (SBB6)

This follows by subtracting the annular compensator from GSR's
compensated drift; the even part has zero first moment on every
annulus. In particular a spurious O(h) deterministic drift is not
inserted when sigma<1.

The large-mark count above r and the small-mark quadratic maximal
inequality give, after every genuine stopping time S,

    P^kappa(sup_(0<=a<=h)|V_(S+a)-V_S|>A h^(1/sigma)
                  |F_S) <= C A^(-sigma),            (SBB7)

for A above a fixed structural threshold and 0<h<=h_0(A). To check
the drift term, put r comparable to A h^(1/sigma) in SBB6. Its size
relative to r is at most C h r^(1-sigma), which tends to zero with h
for every sigma in (0,2). The quadratic martingale bound is
C h r^(2-sigma)/r^2=C A^(-sigma), and the same bound pays the marks
above r. All rates and inequalities are conditional and uniform in
the starting velocity, including velocities of order h^(-1).

Choose A so that the good event in SBB7 has probability at least 1/2.
On it,

    |X_(S+u)-X_S-u V_S| <= A u^(1+1/sigma).          (SBB8)

No future collision is removed in applying this estimate.

## 4. The spatial field makes the better QBT exponent legitimate

Suppose, as an ADDITIONAL premise, each U_(j,i)(t,.) is nonnegative
and L_j-semiconcave on a sufficiently large convex buffer around the
ballistic endpoints and their good-event tubes. The buffer is large
enough for QBT's nonnegative square-root estimate; global
semiconcavity would suffice. Then

    U_i(t,y) <= 2 U_i(t,y') + L_j |y-y'|^2.          (SBB9)

Conditional on a genuine reset birth (S,x,v), the ballistic point
x+uv is deterministic. Multiply SBB9 by the good event, use SBB8,
and divide by its conditional probability. The result is

    U_i(S+u,x+uv)
      <=4 E^kappa[U_i(S+u,X_(S+u))|F_S]
                         +C L_j u^(2+2/sigma).      (SBB10)

The own field is evaluated at its actual physical time. The sharper
exponent 2+2/sigma is valid here because U_i depends only on POSITION.
QBT's older velocity-aligned phase observable had a random endpoint
velocity and retained a good-event indicator on the left. No such
random velocity remains in SBB10.

The semiconcavity premise can also be replaced by a uniform
spatial Lipschitz bound K_j for m_j: the triangle inequality for
|m_j-i| gives SBB9 with a constant multiple of L_j=K_j^2. CPB's
fixed-j smoothness does not bound either L_j or K_j uniformly.

## 5. A genuine two-source ballistic overlap and its exact costs

Choose a fixed reset birth strip J strictly before H. Use the FIRST
constant reset after the beginning of that strip, so there is at most
one selected birth on each path. Its hazard is exactly a_* even in
the filtration retaining I. The two color birth masses are therefore
bounded below on a smaller strip. The moment bound and the fact that
the no-reset sublaw is below the full law allow a fixed R for which
the births with |X_S|<=R still have structural positive masses of
both colors, pointwise in S on that strip. The velocity at that birth
has the common receiver law r_* and is independent of the incoming
history conditional on the reset.

Fix a unit target ball B centered outside B_(2R+3). For u in [h,2h]
and |x|<=R, the subreceiver

    c h^(2m) 1_(x+uv in B)dv                         (SBB11)

is below r_*(v)dv for a sufficiently small fixed c. Its total mass is
comparable to

    p_h=h^(2m-d)=h^(d+2sigma).                       (SBB12)

This is a genuine tag-independent thinning of the reset receiver;
u is an externally observed age parameter, fixed before the thinning.
There is no future-path conditioning. Under ballistic transport its
spatial pushforward is EXACTLY c h^(2m)u^(-d)1_B(y)dy,
independent of x and of the tag. Thus the two colors have a common
ballistic spatial component of mass at least c p_h for every observed
(S,u). By SBB4, their sum of own ballistic deficits is at least c p_h.

Integrate SBB10 over these births and over uniform u in [h,2h]. The
noise term is C p_h L_j h^(2+2/sigma): its source mass must be kept.
The actual deficit term is bounded by C delta_j/h. Indeed the first
selected reset occurs at most once on each path, and its age integral
is a subintegral of the full physical occupation in SBB5. The 1/h
age normalization is real and has not been discarded. Consequently

    1 <= C[delta_j h^(-(d+2sigma+1))
                             +L_j h^(2+2/sigma)].   (SBB13)

This is a conditional communication contradiction if the right side
can be made arbitrarily small. It uses a first genuine source to
randomize the velocity, the common spatial receiving estimator to
represent the second source, and the full actual future between them.
It asserts no actual transition minorization.

For example, if after the legal native limit delta_j=O(alpha) and
one had a bound L_j<=C alpha^(-b) uniform in j, then h=alpha^theta
would close this particular argument whenever

    b/(2+2/sigma) < theta < 1/(d+2sigma+1).           (SBB14)

The open hypothesis is substantial. It has not been supplied by CPB,
GSR, or the natural receiver average.

## 6. Why a routine semiconcave regularization does not supply that hypothesis

Here is a diagnostic of the proposed regularization step, NOT a
counterexample to any full native kinetic premise. In one spatial
coordinate let

    m_ell(x)=(1+sin(x/ell))/2,
    ell_alpha=exp(-c/alpha).

Its Holder seminorm of order alpha/(1+sigma) stays bounded uniformly
in alpha (with c fixed). It is smooth, bounded, and has exact own
zeros for each tag separated by O(ell_alpha). Nevertheless the
semiconcavity constants of (m_ell-i)^2 are at least c ell^(-2).

There is a stronger statement covering nonnegative semiconcave
minorants, rather than just this particular squared field. Suppose
u_0,u_1 are nonnegative L-semiconcave functions and

    u_i(x) <= epsilon at every own zero of |m_ell(x)-i|.

Every x is within C ell of an own zero for EACH tag. QBT's
nonnegative square-root bound therefore gives

    u_0(x)+u_1(x) <= 4 epsilon + C L ell^2.           (SBB15)

A fixed positive complementary gap and epsilon tending to zero thus
force L>=c ell^(-2)=c exp(2c/alpha). A polynomial L cannot achieve
both properties. For exact minorants take epsilon=0; at a nonnegative
minimum the semiconcavity upper tangent has zero gradient, which
also proves SBB15 directly.

This diagnostic satisfies only the indicated range, smoothness,
weak spatial modulus, and static near-bit conditions. It is NOT
asserted to satisfy the PDE, the actual native transport budget,
or a full fixed-horizon collision law. Those stronger conditions
might still supply a new regularization mechanism. The point is
precise: CPB's fixed-j classical regularity and RTC's raw spatial
modulus, by themselves, cannot justify the semiconcavity input in
SBB13. Fixed-j derivative norms cannot enter a structural constant.

## 7. Current disposition and next interface

SBB5 and the valid spatial ballistic error exponent in SBB10 are the
new native reductions. SBB13 is conditional on uniform spatial
regularization of the common receiving field, with all age and rare
receiver costs displayed. It improves the alignment issue from QBT
but does not erase the missing regularization.

An acceleration or kinetic averaging argument would need to establish
strong spatial occupation compactness or a quantitative receiving-field
translation estimate sufficient to replace SBB9. Weak convergence
alone does not transfer a changing Borel decoder, even when each
prelimit native risk tends to zero. The exact original target remains
unresolved by this note.
