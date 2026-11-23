# Low-height decisions shorten the native logarithmic fine scale

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **JLD35**.
Status: proved refinement of JFD, proposed by the root agent and
independently reconstructed here. No current closure is asserted.

Use JFD35, exact e464489feb7334c92d9ae3ddd0171bf1a6dbb576, and the
actual JCL/ZBF caps and signed gauges. Fix B>0, beta=B/H,
ell=exp(-B), and write

    c_R=R-sqrt(ell),
    C_B=(ell^(-1/2)-ell^(1/2))(1-ell).

Take R large enough for JCL and for

    c_R>=4 C_B/(1-ell).                                      (J1)

Define the LOW-height level

    L=-(1/beta)log[1-2 C_B/c_R].                              (J2)

Then 0<L<H. Since 2 C_B/c_R<1/2,

    (2 C_B/B)H/c_R<=L<=(4 C_B/B)H/c_R.                      (J3)

Thus L is comparable to H/R for fixed B and large R.

## 1. Classify the low sets and keep half the gray reserve

At each source the correct extreme decision has loss at most
-c_R E_gray, where E_gray=1-exp(-beta D), D=min(f_0,f_1).
A wrong extreme decision adds at most C_B, with zero surcharge
at both-inactive sources. These are the EXACT JFD receiving
identities, not estimates involving classical derivatives.

Use the nearest-set decision for

    E_i(L)={z:f_i(z)<=L}.

If D>=L, even a wrong decision satisfies

    -c_R E_gray+C_B<=-(c_R/2)E_gray,                          (J4)

by J2. If D<L, the source lies in its own low set. If the two
low sets have separation d_L>0, the decision is correct whenever
the Gaussian noise has norm less than d_L/2. Consequently, for
EVERY finite positive prior mu of mass M,

    F_R(mu)<=-(c_R/2)int E_gray dmu
                          +C_B M P(|N_Gamma|>=d_L/2).        (J5)

If one low set is empty, always choose the other decision;
the same assertion holds with zero error, because every possible
wrong source is already covered by J4.

The source sets and the trial decision are fixed from the actual
fields at the calendar slice. There is no observed-row refit.
As in JFD, this is a variational upper bound for the functional;
the derivative/current still uses its actual old optimal decision.

## 2. Native height separation gives the improved scale

NCF35, exact 6e9d78fadc0ca0422e358a267e57f2a5f27a593c, gives on
opposite active caps the unscaled logarithmic pair estimate

    f_0(z_0)+f_1(z_1)>=c log(1/d_0(z_0,z_1))-C

with its structural constants and native same-time gauge.
Both sources in E_i(L) are active because L<H. Their heights
sum to at most 2L. Converting the native gauge to Euclidean
phase distance therefore gives

    d_L>=c_1 exp[-C_1(L+1)].                                 (J6)

The argument applies also to the closed low sets. Inserting J3
improves the logarithmic separation scale from H to H/R.

For the single future buffer of ZBF35, exact
f406000a830a2ce23c582918ed7f6df7c1128edd, the exact identity
Fhat=s[F_R+R(1+ell)M]-R(1+ell)M yields

    Fhat<=s C_B M P(|N_Gamma|>=d_L/2)
          -s(c_R/2)int E_gray dmu
          -R(1+ell)(1-s)M.                                  (J7)

All three terms have their actual signs. With b(t)>=b_*>0,
s=exp(-beta b(t)), the last coefficient is comparable to R/H
when b is structurally bounded and R/H is small.

For a natural deterministic kinetic covariance with fixed
structural amplitude, J6 and the Gaussian tail imply a
certified strictly negative fine strip at ages

    0<T-t<=tau_(H,R),
    tau_(H,R)=c exp(-C H/R)/
                             [1+log(H/R)]^(sigma/2),          (J8)

after adjusting structural constants, in the regime H/R large.
This is uniform over ALL probability priors and independent of
classical derivative bounds. It is a sufficient strip; the actual
negative strip can be larger.

## 3. Parameter order and the remaining price

For fixed R the result is already a quantitative improvement.
It also allows R=R(H) tending to infinity with R/H tending to zero.
Then L tends to infinity, so native own anchors with uniformly
bounded unscaled heights lie in the low sets for large H.

At those anchors the coarse gray penalty is O(R/H), as is the
additional future-buffer coarse debit. The positive native coarse
Gaussian gap therefore persists in this regime. JCL convexity and
the favorable shifted height source remain valid; their constants
and any chosen observer parameters must still be retained.

The certified logarithmic age length is now O(H/R+log log(H/R)).
If a separate current bound carried a factor R/H, multiplying
that bound by this age length would still give only O(1).
If a genuinely proved residual bound carried 1/H independently
of R, the same arithmetic would instead give O(1/R).
Neither factor is supplied for the missing selected current by
this observation lemma. These are statements about available
upper estimates, not lower bounds on actual debits.

Thus the low-height decision improves the precise native scale
against which a current estimate can be tested. It does not pay
NCA's selected decision/material interaction, infer a relative
clock near the first zero, or resolve the authoritative target.

This note was preserved directly through the GitHub blob API
during the execution-environment outage. No local save or ref
update is claimed.
