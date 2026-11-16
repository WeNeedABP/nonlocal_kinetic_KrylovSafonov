# Audit of the actual-parent product reference gain and terminal weight

Date: 2026-11-16 UTC. Reviewer: /root/fourier_contrast.
Identifier: A-ACP/WAC26, version 1.
Verdict: **NO_GAP_FOUND** at the exact stated reference-map scopes.

Frozen targets:

- ACP26 v1, `notes/native_actual_parent_clock_and_full_product_reference_gain.md`,
  blob `f0afb7629eabfd7e0014ac1c54461452e41fb347`.
- WAC26 v1, `notes/native_weighted_actual_parent_product_reference_gain.md`,
  blob `d89891e5ef50ea1f6d5e476b1d2d5b5c760740e1`.

The exact local blobs were checked. Both candidates were read in full;
the reviewer reconstructed their stopping-count, intercept, near-cone,
age multiplier and full-mark arguments. NLA v2's actual natural row and
canonical drift were checked at the cited interface, blob
`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.

## 1. Actual oscillation count, including overshoots

Fix one deterministic source interval [A,B] and its ACP1 decomposition.
Use successive r-exit stopping intervals, including the final incomplete
one. A completed interval with a jump larger than r/4 is charged to one
such jump, with disjoint half-open intervals using disjoint marks. No
large-jump size is squared. Among the remaining intervals, drift
variation above r/2 uses at most 2 TV(A^r)/r intervals. On every other
completed exit, the small-martingale displacement has magnitude at least
r/2.

The expected sum of all squared martingale increments on the bounded
stopping partition is at most its quadratic-variation increment. One
can stop after n intervals and append B before passing monotonically to
the full count. Conditional at A, ACP1 therefore gives

    E K_r <=1+C(B-A)r^(-sigma)+C(B-A)r^(1-sigma)
          <=1+C'(B-A)r^(-sigma),  0<r<=1.

This argument remains valid with arbitrary large overshoots and no
large-jump moment. Cadlag paths are regulated, hence admit only finitely
many fixed-positive-size oscillations on a compact interval; the truncated
argument also supplies the needed integrable count directly.

For an existing original bounded even stable row, the small bracket and
large count in ACP1 are precisely the truncated second moment and full
outer intensity, while annular compensation has zero drift. For NLA's
natural row Q=q g(v+w)/g(v), bounded logarithmic derivatives give a
uniform small-mark row bound and |Q(w)-Q(-w)|<=C|w|. The exact natural
canonical drift minus the compensator of r/4<|w|<=1 leaves

    b_r=PV int_(|w|<=r/4) w Q(v,w)nu(dw),

whose magnitude is at most C r^(2-sigma). The complete large natural
rate is uniformly finite by NLA12. Thus the claimed natural-parent
application retains its drift and full tail. Its marked reset is a
subchannel of that same complete row, not an extra uncounted process.

## 2. Deterministic far-cone change of variables

On one stopping interval and a receiver u satisfying
|u-V_(tau_j)|>2r, the a.e. derivative of

    a(s)=X_s-su

is V_s-u, with fixed sign and absolute value at least r. The map is
absolutely continuous and strictly monotone; its inverse has the
ordinary one-dimensional change-of-variables property. The pushforward
amplitude is f(s(a),u)/|V_s-u|. Summing the K_r intervals gives at most
K_r terms at each (a,u), so

    ||G||_2^2 <=K_r int ds du |f(s,u)|^2/|V_s-u|.

This verifies the denominator and the multiplicity in ACP7. Receiver
selection uses the same stopping partition for the whole source-time
cell. It is not refitted to the output time or to the kinetic age.
The isolated stopping endpoints carry no Lebesgue source-time mass.

For |f|<=M eta(u-c), distances r<|u-V_s|<1 cost the bounded-density
logarithm, and distances above one cost ||eta||_2^2. This proves ACP8
uniformly in BOTH c and V_s.

The free map is Tf(t,x)=int G(x-tu,u)du. Its spatial transform is
int exp(-iktu)Ghat_a(k,u)du; time Plancherel gives

    int dt dk |k||T_hat_x(t,k)|^2=C||G||_2^2.

Thus the N-block norm is bounded by C N^(-1/2)||G||_2, yielding
ACP9 with sqrt(|J'|K_r). This is an exact intercept identity and does
not assume a smooth parent velocity or any future independence.

## 3. Common age expansion and the near cone

For one output cell J of length at most b, its relevant source times
are contained in an interval J' of length at most 3b. The stated
choice contains every t-h with t in J and h in [b/2,2b].

The smooth positive-age kernel has an integrable scaled-age Fourier
majorant C_L exp(-cD)(1+|lambda|)^(-L), where
D=N^sigma b^(1+sigma). This follows by differentiation on the fixed
positive r=h/b support; powers of D are absorbed in a smaller
exponential. For fixed lambda the source is multiplied by
exp(-i lambda s/b), which is independent of k and keeps every bound
in Section 2. The remaining k-dependent Fourier coefficient is a
bounded output multiplier. Minkowski therefore transfers the far-cone
identity to the reference kernel without exchanging a k-dependent
source input through Plancherel.

The near receiver interval has length 4r, so its velocity L2 mass is
at most 4r M^2||eta||_infinity^2, independently of the parent center.
At each fixed source time, the change zeta=hk gives

    int_(b/2)^(2b) dh int_(N<=|k|<2N) |fhat_s(hk)|^2 dk
       <=C||f_s||_2^2,

because the remaining integral of dk/|k| is bounded by a fixed
logarithm. The spatial phase exp(-ikX_s) has modulus one. Cauchy--
Schwarz in the age integral supplies b, and the source-cell integration
supplies another O(b). The resulting norm is exactly C M b sqrt(r)
||eta||_infinity exp(-cD), as in ACP12.

## 4. Parent averaging, output cells and all marks

Minkowski in the parent law and E sqrt(K_r)<=sqrt(E K_r) turn the
far-cone factor into sqrt[|J'|(1+b r^(-sigma))]. The output cells
are disjoint; their squared norms add regardless of overlaps among
the source intervals. There are O(H/b) cells in the nonempty range
b<=2H, including the possible final short cell. This gives exactly
the two terms in ACP13:

    sqrt(b r),
    N^(-1/2)sqrt[(1+b r^(-sigma))(1+log(1/r))].

For each fixed physical mark, the original source label remains fixed
before these estimates. On |w|<=1/(Nb), the centered cosine and its
needed scaled-age derivatives carry C(Nb|w|)^2. For larger marks,
the three terms are the original receiver and two constant receiving-
velocity shifts. The far and near estimates are uniformly invariant
under those shifts of eta. Thus full-mark Minkowski costs exactly
C_sigma(Nb)^sigma, not an intensity cutoff.

With r_N=(1/4)N^(-1/(1+sigma)) and
b_N=N^(-sigma/(1+sigma)), b_N r_N is C/N and
b_N r_N^(-sigma) is structural. This proves ACP16. The dimensionless
age series is summable at negative infinity because sigma>0, and at
positive infinity by exp[-c 2^(j(1+sigma))]. The resulting exponent
is (sigma-1)/(2(1+sigma)), with sqrt(log(eN)). Its strict positive
Sobolev range when sigma<1 is correct.

At fixed t,k the full paired mark integral is bounded by
C M |k|^sigma int_0^t (t-s)^sigma ds. This identifies the full Fourier
map before Fatou and does not assume a density. Uniform block bounds
and the strict square sum then give the stated Sobolev conclusion.

## 5. WAC's age-dependent radius and the weighted kernel

When Nb>=1, choosing r=(4Nb)^(-1) gives E K_r<=C(1+D). Its near
term is C N^(-1/2), and its far term is at most
C N^(-1/2)sqrt(1+D)sqrt(1+log(Nb)). The polynomial in D is paid
by the stable damping. When Nb<1, applying the near-cone Plancherel
calculation to the entire receiver gives C M sqrt(Hb)||eta||_2.
Thus WAC5 is the legitimate sharper single-band bound for the actual
parent, not an application of the fixed-carrier theorem to a moving
source.

For one terminal velocity mode, the exact reference phase is
exp[-ikx-i(xi+hk)v], with damping
exp[-a0 int_0^h |xi+uk|^sigma du]. On h=br, the exponent E(r)
is bounded below by cD0, where D0=b[|xi|^sigma+(Nb)^sigma], while
E' is bounded by CD0. The function |A+Br|^sigma is absolutely
continuous for every sigma>0, even across its zero, and its total
variation on the fixed r interval is at most C(|A|^sigma+|B|^sigma).
This gives ||E''||_1<=CD0, not an unjustified bounded higher derivative.

Consequently chi exp(-E) has W^(2,1) norm bounded by
C(1+D0)^2 exp(-cD0), hence by C exp(-c'D0). Two integrations by
parts suffice for the integrable Fourier majorant (1+|lambda|)^(-2)
in WAC8. The terminal factor exp(-i xi v) stays in the common source
input and does not affect its norm or the stopping count.

## 6. Weighted marks and the logarithmic age sum

Put K=|xi|+Nb. On |w|<=1/K, the paired multiplier
cos((xi+bk r)w)-1 and its first two r derivatives are all bounded by
CK^2w^2. Combining them with the preceding W^(2,1) kernel estimate
gives CK^2w^2 exp(-cD0). On larger marks, use the same three exact
receiving-velocity shifts, now retaining their unit-modulus terminal
phases. Their constants are uniform in the shift.

The complete mark integral is therefore C K^sigma, bounded by
C[(Nb)^sigma+|xi|^sigma]. Integration against the terminal Fourier
variation gives exactly the G0 and G_sigma terms in WAC10. No
velocity receiver norm is evaluated at a different mark/output diagonal.

For the zeroth-order age factor L(N,b), ages below 1/N sum to
C N^(-1/2). Between 1/N and b_N, summing
N^(-1/2)sqrt(1+log(Nb)) over dyadic ages gives the stated upper
bound C N^(-1/2)[log(eN)]^(3/2). Larger ages are exponentially paid.
This proves WAC11 and both the second term of WAC3 and the bounded
product potential estimate WAC4. The first term uses the full-mark
age sum already checked in ACP/FTC.

The full Fourier domination is C M[(h|k|)^sigma G0+G_sigma] per
source mass. It justifies the finite-annulus and terminal-Fourier-cutoff
passages before Fatou. The logarithms are harmless only in the stated
STRICT Sobolev ranges; no endpoint sum is asserted.

## 7. Natural conjugation and exact scope

From L^g phi=g^(-1)L_q(g phi)-V_g phi, adjoint algebra gives

    g^(-1)L^(g,*)B=L_q^*(B/g)-V_g(B/g).

For B=m_s tensor (r g/a_*), B/g=(m_s/a_*) tensor r. This verifies
WAC12 with its unchanged parent law and explicit source normalizer.
The original q in the collision term is increment-even; the parent
continues under its actual generally non-even natural row. The Student
ground has all derivatives integrable, so both Fourier moments required
by WAC1 are finite for the stated sigma range.

The endpoint spatial observable after undoing the ground transform is
indeed terminal multiplication by g, which is exactly what WAC pays.
It does not pay the remaining transport/current commutator, the
nonproduct old-prior forcing, or the complete native variance-loss test.

ACP/WAC allow the bounded label to retain the whole parent path because
their deterministic estimates precede parent averaging. This does not
make the future variable-row propagator equal to the constant reference.
That future is explicitly excluded. Likewise the theorem's source is a
literal product reset with full receiver and bounded actual gates, not
the whole evolved phase occupation. No tiny source fiber is normalized.

Both conditional reference-map theorems and their claimed original/
natural-parent interfaces are supported at these precise scopes.
**NO_GAP_FOUND.**
