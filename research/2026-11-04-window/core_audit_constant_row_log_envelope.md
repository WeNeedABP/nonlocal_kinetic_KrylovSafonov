# Independent audit of the constant-row logarithmic envelope tradeoff

Date: 2026-11-04. Auditor: /root/core_response.
Source: root_constant_row_log_envelope_tradeoff.md (CLG).
Frozen source Git blob:
fc0f21673892231e97a28ceedbdafdb03036864b.
Verdict: **NO_GAP_FOUND** in the stated auxiliary construction and
parameter comparison. This is not an audit of a complete target proof;
CLG expressly leaves the target unresolved.

Read in support: NPL, LSCN, JSE, and OEG's linearized weak-Dynkin
interface. I reconstructed the logarithmic source sign, the whole-row
replacement debit, the native initialization, and the scalar infimum
limit independently.

## A1. Native sign and envelope transfer

For u>0 with Tu+L_k u=s,
\[
T(-\log u)=\frac{L_k u}{u}-\frac{s}{u}
=\int\{\exp(F(v)-F(v+w))-1\}k(w)\nu(dw)-\frac{s}{u}.
\]
The integral is evenly paired. Therefore the lower bound in CLG1 has
the correct native actual-time sign.

At a Galilean SUP contact, the exact transported input competitor
gives T_cG>=T_vF. At each receiving mark the shifted input competitor
gives Delta G>=Delta F, so exp(-Delta F)>=exp(-Delta G).
Both inequalities have the favorable direction for the lower native
source bound. The finite-source extremal repair is legitimate:
the negative nonlinear exterior integrand is bounded below by -1,
and its omitted integral is at most C R^(-sigma). Its possibly large
positive part is favorable. Before truncation, original polynomial
growth and strict positivity make the full paired collision finite.
Thus no continuity of the original Borel tail or evaluation of an
essential row on a collapsed contact set is being assumed.

## A2. The whole constant-row debit

Let z=delta^2 G/2. Evenness of k permits pairing, and arithmetic-
geometric mean gives
\[
\frac{k}{2}(e^{-\Delta_+G}+e^{-\Delta_-G}-2)+u z
\ge k(e^{-z}-1)+u z.
\]
For z>=0 the right side is nonnegative because u>=k.
For z=-y<0 it is at least
\[
\lambda(e^y-1)-u y.
\]
This last function has a finite structural minimum. Separately,
e^y-1>=y gives the lower bound -(u-lambda)y.
The envelope's lower second-difference estimate is
z>=-B(1+t^2)|w|^2. Combining the two lower bounds gives precisely
-C min(B(1+t^2)|w|^2,1), with a structural C.

The radial integral splits at [B(1+t^2)]^(-1/2):
\[
\int_0^\infty \min(br^2,1)r^{-1-\sigma}\,dr
=\left(\frac1{2-\sigma}+\frac1{\sigma}\right)b^{\sigma/2}.
\]
This verifies the power B^(sigma/2) and its sign. There is no
coefficient derivative, hidden receiver symmetry, or old-law ledger
in this computation.

## A3. Actual-law and initialization interfaces

At fixed alpha, B and horizon, the active-input set is compact on
each output compact, by the positive polynomial barrier. The finite
classical input construction therefore supplies local Lipschitz
envelopes and the one-sided Hessian measure bound. The latter makes
the constant stable generator locally L^1. After an auxiliary distant
cutoff, mollifying the LINEAR constant-row inequality is valid.
The velocity generator commutes with convolution; the transport
commutator is bounded by the fixed Lipschitz constant times the
mollifier radius. Positive-time phase absolute continuity of the
additive kinetic stable law pays almost-everywhere source terms.
The actual postjump exit value and the logarithmic growth at infinity
are correctly retained.

For either native label, take its original compact receiving
initialization. Its corresponding positive deficit u has
E u<=C alpha, including the bounded barrier on that compact.
At the zero-shift envelope competitor,
\[
0\le h_\alpha-G(0,Z_0)\le\log(u(0,Z_0)/\alpha).
\]
Jensen's inequality therefore gives an alpha-independent initial
expected deficit. The resulting Dynkin estimate is CLG7, with a
constant depending on the fixed horizon. It is not asserted uniformly
through an uncontrolled horizon change.

## A4. Shared-profile gap and limits

For active inputs at kinetic distance d<=1, the sharp modulus and
the lower barrier P>=1 give
\[
a_0+a_1\ge2+(1-d^\alpha)/\alpha,\qquad a_i=u_i/\alpha\ge1.
\]
Since a_0a_1>=a_0+a_1-1, CLG8 follows. The kinetic-to-Euclidean
shift estimate on a fixed time strip gives the penalty lower bound
c_T B d^(2(1+sigma)); for d>=1 it gives c_T B. This verifies CLG9
without asserting that its scalar worst case is realized by a native
solution.

For fixed B, the scalar infimum converges as alpha tends to zero.
Indeed bounded minimizing values cannot have alpha x>=1, where the
logarithm diverges like log(1/alpha), and on alpha x<=1 the inequality
1-e^(-alpha x)>=c alpha x confines x to a fixed compact. Uniform
convergence on that compact proves the claimed limit. This order of
limits is essential.

The split at x=(log B)/(4(1+sigma)) proves the lower log log B bound.
The trial value x=(log B+log log B)/(2(1+sigma)) proves the matching
upper bound. I find no hidden power or single-logarithmic gain.

## A5. Overlap and conclusion

An additive kinetic stable law has a common positive phase component
for compact initial phases on a fixed buffered time interval. The
finite-large-mark argument stated in CLG is sufficient: two separated
mark times give an invertible phase map, and an additional bounded
large-mark channel can keep the two solved marks uniformly away from
zero. Restricting the remaining independent additive path to a bounded
event leaves a positive uniform component. This is a claim for the
constant additive driver, not arbitrary predictable stable rows.

Integrating the deterministic nonnegative deficit gap against this
common component gives only
\[
\theta I_B\le C_T(1+B^{\sigma/2}).
\]
The ratio of the guaranteed gap to this error tends to zero as B
increases. CLG correctly treats this as a tested parameter tradeoff
for the stated replacement, rather than a counterexample or a
general impossibility result for logarithmic methods.
