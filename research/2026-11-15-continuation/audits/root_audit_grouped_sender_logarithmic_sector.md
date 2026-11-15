# Scoped audit of the grouped sender logarithmic sector

Date: 2026-11-15 UTC. Reviewer: /root.
Source: SLC v1, b7d11f600e71b2d5593631cb3abecae6321cd117.
Verdict: CHECKED / NO GAP FOUND in the exact finite-rate reduction.
SLC11 remains an OPEN sufficient estimate.

## Binding and provenance

The complete frozen SLC source was read through the GitHub connector.
FCL v1 c660ddcf041cbbd39a7383a1761c5e98a535857f and its fresh
audit540c85143c4e219538c165671a4916a602a68ec5, RBI v1
9cac6d765e5de16cb2f9417efbdce98757891357 and its fresh audit
2727a3b357dce7adb04076ef04c279bf4dbd084e, were used at their
literal source/finite-cutoff/raw-face scope. The reviewer previously
reconstructed FCL and proposed keeping the incoming/sender terms
grouped; this discussion is disclosed. The product algebra and all
signs were independently recomputed for this frozen note. This is
a scoped written check, not a formal verification or an audit of
a completed target proof.

## 1. The exact raw identity

Let A=D_0+L_c denote the actual latent generator and let
R_i=h_(i,+)/h_i. From reference harmonicity,
A log h_i=int[c log R_i-d_ref(R_i-1)]nu.
The native coordinate satisfies dp_i=dM_i-chi dK_i.
The jump chain for phi(p)=p log p-p gives
A phi(p_i)=int c d(p_(i,+)|p_i)nu-chi log(p_i)dK_i/dr.
The product p_i log h_i has three contributions:
p_i A log h_i, the native loss -chi log(h_i)dK_i/dr,
and the actual jump cross int c Delta p_i log R_i nu.

Subtracting this product from phi(p_i) and summing h_0+h_1=1
gives exactly
D_raw(T)-D_raw(s)=N+J_H-C_log-X-K_log.
In particular J_H uses the REFERENCE row, X uses the ACTUAL row,
and C_log has c-d_ref with the stated minus sign in the identity.
No posterior or ordinary/incoming identification occurs in this
direct raw computation.

## 2. The cross estimate is uniform in the physical cutoff

The scalar inequality in SLC6 has the correct orientation for both
signs of t. One direct check is to divide by b and put r=a/b.
For 0<r<=2, d(r|1)>=(r-1)^2/4 and
e^t-1-t>=c t^2/(1+|t|). Young's inequality then gives the bound
with C_epsilon(1+L). For r>=2, d(r|1)>=c(r-1), so the
(1+L)d term alone pays |r-1||t| after enlarging the constant.
This verifies the stated inequality for arbitrary positive a,b,
rather than only near equality.

At every remaining physical mark c/d_ref is bounded by the
original ellipticity ratio, since their receiving ground is common.
Choose the scalar epsilon small enough for that ratio. Integration
therefore gives |X|<=theta J_H+C_theta(1+L_eta)N with no total-rate
factor and no receiving-posterior lower bound. BPE/FCL pay N by
C ell(d_delta). The actual loss measure is nonnegative, and the
bounded score log(p_i/h_i) pays K_log by C L_eta d_delta.
All original receiving tails remain.

## 3. Source, terminal face and direction of the remaining gate

The raw source floor uses the same common U_delta as GSL, with
the two own-bit replacement errors paid. The terminal upper uses
the actual RAW harmonic and own-bit fine bounds. It is not obtained
by reversing Jensen from the projected terminal entropy. These
inputs give the stated SLC9 with
Delta_delta=d+C_(j,R)M delta^((2-sigma)/2).

Rearranging the exact identity and applying the absolute cross and
loss estimates yields
c_0+(1-theta)J_H
 <=C_log+C_theta[(1+L_eta)ell(d_delta)+L_eta Delta_delta].
Dropping the favorable N only weakens this inequality. Therefore
the sufficient new estimate is an UPPER bound
C_log<=(1-vartheta)J_H+o(1), with theta<vartheta.
Reversing that direction would not prove the desired contradiction.
The note has the correct direction and keeps the estimate open.

The prescribed L_eta=O(alpha^(-p)), p<1, makes the native
alpha log(1/alpha) error vanish. Fixed-j approximation constants
occur only in the cutoff approximation debit. They may not enter
the proposed structural absorption constant.

## 4. Conditional cancellation and paired mark form

Since h is observable, D_raw=D_projected+V is exactly the
conditional Bregman projection identity. RBI's exact equation
V(T)-V(s)=In+Diss-Out-Cross_even-Loss_cov
has the signs needed to combine with the projected chain.
The direct raw computation above verifies the resulting identity
without assigning limits to individual In and Out terms.
Each of those positive terms may carry the divergent cutoff rate.
Their subtraction must precede any limit.

For a fixed original sender, b_orig=q(r,z,w)-q(r,Y,w) is even
in w. Pairing the complete w and -w contributions in C_log
therefore gives one half of b_orig times D_g log h, multiplied
by the sender p_i. Both receiving ground ratios belong to D_g;
an unweighted second difference would be incorrect. This
representation does not bound that harmonic curvature by the
native curvature of p, nor does bounded contrast sign it.

The potential e/anchor integration by parts remains a new obligation:
same-original-state parameter regularity does not differentiate the
fixed-observation sheared spatial prior. No anchor face or auxiliary
boundary may be removed through this audit.

SLC is a supported exact reduction and native cross payment. It
does not prove SLC11, FCL27 or the unrestricted Hölder estimate.
This new audit was written through GitHub while the local runtime
was unavailable; no local filesystem operation is claimed.
