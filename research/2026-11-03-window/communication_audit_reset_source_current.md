# Audit: bounded-mean reset sources and the complete signed current

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the conservative fixed-copy/current-transfer
scope. No favorable upper bound on the original EWR current follows.

Audited in full:
alternative_reset_source_spatial_current_cancellation.md,
b3e36907824075263398e3104cde262d2a70e309.

CST was independently audited previously. The complete LAF fidelity
note b97bed3a45f1e921baa195ee582024fc0d9a3177 was also read for RSC18.

## ARS1. Genuine non-even source inside the unchanged even row

The shifted bump Gamma_v(w)=g0(w-m(v)) has constant total mass one,
bounded support B0+||m||, and mean m(v). The displayed small constant
lambda0 makes its density at most half the original stable lower
bound on its entire support. Thus it is an actual marked channel
of the old row at constant rate.

Only that channel is non-even. The physical row, all residual jumps
and every source future remain original. Splitting this channel
does not produce an independently drift-free residual process,
and RSC makes no such assertion.

Because X and I do not jump at the marked velocity event, its
spatial/colored birth is still exactly lambda0 mu^i. Hence the
affine spatial reaction and the seed normalization are unchanged.
There is no hidden state-dependent rate or immutable-label reset.

## ARS2. First-order expansion and true POST chronology

The original focal identity applies to the source POSTfuture
because the full future row remains even. Its comparison with the
ordinary future uses the same PREhistory, with the genuine shifted
mark law on that history.

The Taylor correction for the spatial kernel is
-u m(V_pre).grad g, with the displayed negative sign. Its second
order remainder costs u^2 ell^-2 because the source marks are
bounded. For the first-order correction, replacing the ballistic
center by original X_t costs u times the focal estimate for grad g,
namely u^(2+sigma)ell^(-1-sigma). Replacing m(V_s) by m(V_t) costs
u^(1+beta/sigma)ell^-1. The latter uses bounded Lipschitz m and a
sub-stable increment moment, not an initial velocity moment.

The W^(3,1) stable-copy derivative input is justified by the stated
small/large mark decomposition: the bounded-mark characteristic
function is Schwartz after differentiating its exponential, and its
inverse is a smooth density with integrable derivatives. Convolution
with the finite large-mark probability preserves those L1 derivative
bounds. Scaling supplies the powers of ell. This concerns the
independent additive copy only.

Thus RSC6 and its exponential age average retain all actual source
POSThistories and the same immutable initial I.

## ARS3. Positivity before the perspective expansion

The bounded stable-copy score gives
|div j_m^i|<=C||m|| ell^-1 p_i. Consequently the formal comparison
populations are positive and at least lambda0 p_i/2 on the stated
eta/ell range.

For Phi(p,q)=q^2/p, differentiation in
(-div j_m,-div j_m^1) and integration by parts gives

    2 int grad b.(j_m^1-b j_m)=W_m.

The sign is positive. The exact perspective remainder is a square
divided by the positive comparison mass, so it is bounded by
C lambda0 eta^2||m||^2 ell^-2. The binary perspective is Lipschitz
in the two nonnegative colored masses; the actual-versus-comparison
L1 error therefore has the stated linear cost.

The refitting estimate RSC10 also holds without assuming a pointwise
lower bound for the ACTUAL P. Where P is at least half its positive
comparison, the ratio difference is paid directly by colored L1
error; on its complement the comparison mass itself is paid by
|P-bar P|. The remaining comparison-versus-original square costs
eta^2 ell^-2.

## ARS4. All four faces and the quantitative diagonal

The compatible balance is

    D d_eta
       =W_eta-lambda0 W-eta^-1 d_eta
                               -lambda0 eta^-1 R_eta.

For w=exp[-a(t+tau)], Dw=0. Integrating gives exactly
the physical terminal face minus the physical initial face,
plus the lower-copy face minus the upper-copy face. Rearranging
therefore has the PLUS signs for both bulk reaction terms written
in RSC12. The seed makes the initial face zero; the other three
faces are retained and vanish at fixed positive copy scale.

The finite-age coefficient satisfies
int_0^T |1-a_eta/eta|dt<=2eta, so its initial layer is paid.
The first-order limit is consequently
lambda0^-1 W_eta,w -> W_w+int w W_m.

Integrating Q_eta/eta with ell_tau proportional to
tau^(1+1/sigma) gives precisely

    eta tau0^(-1-2/sigma),
    eta^sigma tau0^(-sigma),
    eta^(beta/sigma)tau0^(-1/sigma).

The fourth remainder is the second multiplied by at most
C eta/ell_tau0 and is absorbed on the stated range. The lower-copy
face eta/ell_tau0 and its error terms are bounded by the same
displayed quantities. Thus M>max(1+2/sigma,1/beta) is a valid
eta=tau0^M diagonal. No current is asserted to vanish merely
because this transfer error vanishes.

## ARS5. Reset, tails, and the remaining sign

For m_R(v)=-chi(v/R)v, the true source POSTvelocity has density
g0 centered at zero on |v|<=R. Its filler channel outside this core
keeps exactly the same rate. Source selection does not depend on
the independent copy horizon, which is essential to the previous
D identity.

The limiting current is W-W_(chi_R V). At sigma>1, the global
first-moment tail follows from the actual stable maximal tail and
bounded initial velocity. At fixed positive copy scale it removes
the physical tail current as R tends to infinity.

The resulting quantity is -partial_tau E integrated against w:
W equals the physical-velocity current minus the copy derivative.
Increasing the stable spatial copy scale decreases binary
information, so this remaining term is NONNEGATIVE.
The reset therefore isolates the adverse positive copy term
rather than proving the desired upper bound.

For sigma<=1 the required global first moment is not supplied;
the note retains the finite-R statement and does not import a
global tail conclusion from weighted LOCAL LVM.

Finally RSC18 is exactly LAF's stopping-time Jensen/source-count
fidelity estimate. It uses the genuine source POSTvalue and
constant count compensator, and it does not require even source
marks or independence of the terminal error from the count.
This time-integrated fidelity has no inverse-age loss. It is not
a uniform bound for the distinct unnormalized weighted row energy.

The source classification, current sign, all faces, legal cutoff
order and remaining positive copy-information term are therefore
consistent at the stated exact scope.
