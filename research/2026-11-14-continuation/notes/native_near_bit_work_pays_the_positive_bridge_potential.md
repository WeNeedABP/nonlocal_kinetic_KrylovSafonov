# Native near-bit work pays the positive bridge potential

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **BPE**, version 1.
Status: positive exact bridge estimate. No terminal-ground reaction
closure or posterior-refitting estimate is claimed.

RHP bounds a compensated reference drift by a fraction of its positive
potential. Applied to the SAME immutable-bit error square, that fraction
can be absorbed and the positive potential itself is paid. This gives
a useful stronger consequence of FQI/FQD's actual native work. It does
not involve a spatial derivative of a posterior or a receiving field.

## 1. Scope and the three actual budgets

Use the original conservative source-free continuation after t_0, the
same immutable bit I, and RBE/RHP's exact IRA experiment, with h=1,
fixed Gaussian floor epsilon>=0, a=A tau, and structural A as in RHP.
The terminal k and the full physical q are unchanged. Let

    h_B(T,t,X,V,I)=B^T(t,X,V)-I,        0<=B^T<=1,
    V_ref=ell_0+C_*>=0.                              (BPE1)

The letter h_B denotes an error, not an output density. The common
field B may depend on T. Its generator and square identities are
assumed on the ORIGINAL natural Q law in the established extended
sense, with the full compensated mark form. Put mu_i=gM_i.

On the actual finite (T,t) domain O, let

    W_B=int_O z int (|D_QB|+Gamma_QB)dmu dt dT,
    A_B=int dz int_J sum_i int |B^T-I|^2 dmu_i,
    E_B^end=int_J [z int |B^T-I|^2dmu]_(final time) dT.
                                                               (BPE2)

All actual domain endpoints are used in E_B^end. One can include both
endpoint values in its definition for convenience. No fixed-field
horizon factorization is assumed, and no reciprocal-tau trace is
included in W_B. The observation mass bound and the full-tail score
bound from RFS give, pointwise in (T,t),

    E_N |h_B|^2<=C int |B-I|^2dmu,
    E_N[|Y.grad log k(W)| |h_B|^2]
                          <=C z^(-1)int |B-I|^2dmu.  (BPE3)

The second estimate is exactly the full-tail integral
int K_a(y)|y||grad k(v+y)|dy<=C. It is uniform in a,v and does not
drop large reference receivers.

## 2. The exact fixed-output error ledger

Write D_(gK)=D_Q+C_K for the conservative fixed-output bridge
operator. The exact potential of its unnormalized IRA observation is

    ell=ell_0+chi/ tau-1/(tau z),
    chi=Y.grad log k(W).                              (BPE4)

The original Jacobian, lower reference face, physical ground action,
terminal k reaction, and 1/z normalization are all contained in BPE4.
Since I is immutable, the SAME field error satisfies

    d E_N h_B^2/dt
      =E_N[2h_B D_QB+Gamma_(gK)B+2h_B C_KB
                                      +ell h_B^2].  (BPE5)

This is a nonoptimized immutable-bit square, so there is no derivative
of an output posterior. Physical time/transport are part of D_QB.
There is no T_WB or receiver-state generator substitution in BPE5.

RHP7 applies with r=chi_test=h_B. Choose its Young parameter once so
that 2|E_N h_B C_KB| costs at most (1/2)E_N V_ref h_B^2 plus a structural
multiple of int Gamma_QB dmu. The remaining native generator term is
bounded by the original observation mass bound. Hence

    d E_N h_B^2/dt
      >=E_N Gamma_(gK)B+(1/2)E_N V_ref h_B^2
        -C int (|D_QB|+Gamma_QB)dmu
        -(C_*+1/(tau z))E_N h_B^2
        -(C/(tau z))int |B-I|^2dmu.                  (BPE6)

Every retained square is nonnegative and contains every physical
mark. No boundedness of q derivatives or of a receiving curvature
is needed.

## 3. Absorption in the actual critical clock

Choose the forward integrating factor omega=z exp(C_* t), equivalent
up to fixed structural factors to z exp(-C_* tau) at fixed T. Its
logarithmic derivative is C_*+1/(tau z). Multiplying BPE6 by omega
cancels both displayed negative scalar coefficients. The last term
integrates to at most C A_B because dt=tau dz. Thus

    int_O z E_N[Gamma_(gK)B+V_ref(B-I)^2]dt dT
                   <=C[W_B+A_B+E_B^end].             (BPE7)

The initial nonnegative error face has the favorable subtracted sign;
it may be retained instead of discarded. The factor exp(C_*t) is
bounded above and below on the fixed physical horizon. This proves
BPE7 with constants independent of the fine floor and Gaussian floor.

The proof first holds at the native regularized finite stage with
finite physical cutoffs. RHP's complete bounds, the extended generator
identity, and nonnegative lower semicontinuity retain the full square
and potential. For a killed realization its actual negative exit
error face must be appended; it is not silently discarded. The
stated conservative continuation avoids that extra term.

## 4. Consequences for the tested common cost fields

For FQD's field F_p (or U_p), its own-bit values, weighted endpoints,
and critical work give

    int_O z E_N[V_ref(F_p-I)^2]dt dT
                <=C[p+M(M/N)^p].                    (BPE8)

Its full fixed-output bridge square has the same bound. The terminal
atom cost M(M/N)^p is retained. For FQI's sliding ratio, the corresponding
bound is C, with its real future edge and actual endpoint values still
present through W_B. These are native statements on the ORIGINAL
population; no additional source or law transfer has been made.

For any fixed original posterior u(F), the elementary pointwise Young
comparison now gives a useful uncentered potential transfer:

    |(I-u)^2-(B-u)^2|
                <=eta (I-u)^2+C_eta(B-I)^2.           (BPE9)

Thus replacing the bit by B in the favorable V_ref loss costs a
fraction of that SAME risk potential plus the BPE7 remainder. This
step needs no lower bound on a compact output density.

## 5. Exact limit of this improvement

BPE9 keeps the ORIGINAL posterior u. If the field is refitted to its
own posterior b(F)=E_N[B|F], the output-dependent error is

    b-u=E_N[B-I|F].

BPE7 controls E_N[V_ref(B-I)^2]. It does not automatically control

    int p(F) E_N[V_ref|F]
                         |E_N[B-I|F]|^2dF.          (BPE10)

Conditional Jensen only replaces the final square by E[(B-I)^2|F];
it does not move V_ref inside that error correlation. The resulting
cross term is precisely the posterior-centering issue. No covariance
sign or product conditional law has been assumed to remove it.

Likewise the theorem does not control T_WB at the reference receiver,
nor the parent/receiver spatial commutator. The positive bridge
potential is therefore genuinely paid for the SAME near-bit error,
while the original RKR terminal-ground reaction remains a distinct
signed-current obligation.

Exact dependencies: RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`;
RBE `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`;
RFS `1750efea8807ec9b854825811418703fdaf4d52e`;
FQD `834794b5fbccbc9cbbbdeb2419350f36be25e709`;
FQI `b570444daa55b2a21c67dd04c8352c2f208379bd`.

Provenance: this consequence was derived here from RHP's exact drift
absorption while testing the new common fine-cost fields. It strengthens
their positive-potential interface, with the posterior-centering and
receiver transport limitations recorded explicitly.
