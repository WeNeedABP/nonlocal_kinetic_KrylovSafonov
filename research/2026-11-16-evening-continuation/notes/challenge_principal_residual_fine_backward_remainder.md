# Exact fine-principal remainder after paying the coarse backward contribution

Date: 2026-11-16 UTC. Author: /root/challenge_geometry.
Identifier: FPR26, version 1.
Status: complete quantitative isolation; independent audit requested.
The fine-remainder estimate stated at the end is OPEN. No reference
law is substituted for the native parent or harmonic field.

## 1. Keep the actual unrestricted native stage

Work at one NLA smooth classical stage, with the SAME actual natural
harmonic \(U\in[0,1]\), full original even row
\(\lambda\leq q\leq\Lambda\), ground
\[
 g(v)=c_g\langle v\rangle^{-d-\sigma},\qquad
 Z=\int g^2,\qquad \eta=g^2/Z,\qquad Q_g=q\,g(v+w)/g(v).
\]
Every source time lies at least a fixed \(\Delta>0\) before the end
of the harmonic strip. The actual source measure \(d{\cal S}\)
retains its parent position \(X_s\), bit \(I\), birth coordinate and
predictable receiver-independent gate. Put
\[
 M=\int d{\cal S},\qquad
 \delta=\int d{\cal S}\int\eta(v)|U(s,X_s,v)-I|\,dv.             \tag{FPR1}
\]
The actual receiving work \({\cal E}_{\rm src}\) is LOR3/BAT5's
complete product trace. No finite residual activity or weighted
residual moment is assumed here.

Fix one constant \(a_0\in[\lambda,\Lambda]\), set \(b=q-a_0\),
and let \(S_h\) be the constant kinetic \(a_0\)-stable semigroup.
The ORIGINAL \(b\) is even in the physical mark. Its natural
counterpart need not be even.

For \(i=0,1\), write \(e_i=|U-i|\) and \(F_i=g e_i\). The exact
ground equation gives
\[
 (\partial_s+A_0)F_i=-(L_b-V_g)F_i,\qquad
 V_g=L_qg/g,\qquad |V_g|\leq C.                              \tag{FPR2}
\]
Here \(F_i\) is the ACTUAL harmonic field conjugated by \(g\).
It is not the adjoint associated with a cutoff or constant law.

## 2. Separate the genuinely principal fine term

Fix \(0<\rho\leq1\), and let \(L_{b,<\rho}\) use \(|w|<\rho\).
At each finite symmetric annulus, product expansion gives
\[
 L_{b,<\rho}F_i
 =g L^g_{b,<\rho} e_i+e_i L_{b,<\rho}g,                       \tag{FPR3}
\]
where the first term means exactly the symmetric-PV limit
\[
 {\cal T}_{\rho,i}(s,x,v)
   ={\rm PV}\int_{|w|<\rho}
       b(s,x,v,w)g(v+w)[e_i(s,x,v+w)-e_i(s,x,v)]\nu_\sigma(dw).
                                                                  \tag{FPR4}
\]
This notation retains the canonical natural drift; it does not
turn the signed residual into an even natural Markov row.

The second term in FPR3 is uniformly harmless:
\[
 |e_i L_{b,<\rho}g|
                 \leq C\rho^{2-\sigma}g.                    \tag{FPR5}
\]
Indeed original evenness gives a second difference of \(g\), and
\(|\delta_w^2g(v)|\leq C g(v)|w|^2\) for \(|w|\leq1\).
No derivative of \(U\) or \(q\) enters FPR5.

Choose one fixed \(\ell=\min(\Delta,1)\). Define
\[
 \begin{split}
 G_{\rho,i}(s)
   ={}&S_\ell F_i(s+\ell)\\
     &+\int_0^\ell S_h[
          L_{b,\geq\rho}F_i-V_gF_i
                         +e_i L_{b,<\rho}g](s+h)\,dh,\\
 R_{\rho,i}(s)
   ={}&\int_0^\ell S_h[{\cal T}_{\rho,i}(s+h)]\,dh.
 \end{split}                                                  \tag{FPR6}
\]
Pointwise classical Duhamel for the ALREADY EXISTING actual \(F_i\)
proves
\[
 F_i=G_{\rho,i}+R_{\rho,i}.                                   \tag{FPR7}
\]
This identity holds at every source point, including atomic parent
positions. NLA4's actual smooth flow supplies individual bounded
phase derivatives at this stage; the constant-process Dynkin identity
does not require an actual parent density.

There is only ONE fine field:
\[
 {\cal T}_{\rho,1}=-{\cal T}_{\rho,0},\qquad
 R_{\rho,1}=-R_{\rho,0},                                     \tag{FPR8}
\]
because \(\Delta e_i=(1-2i)\Delta U\).
Write \(R_\rho=R_{\rho,0}\). Thus the fine remainder's energy
depends on the uncolored actual source parent and the common actual
\(U\), not on an independently refitted label field.

## 3. The entire coarse contribution has a uniform higher Sobolev bound

The exact full-tail envelope is
\[
 |L_{b,\geq\rho}F_i|+|V_gF_i|
                  +|e_iL_{b,<\rho}g|
                       \leq C\rho^{-\sigma}g.                \tag{FPR9}
\]
For \(\rho\leq|w|\leq1\), use bounded-shift comparison of \(g\)
and the finite mark mass \(C\rho^{-\sigma}\).
For \(|w|>1\), the full Student convolution estimate pays the
receiving region, while the sender term has finite stable mass.
FPR5 pays the remaining fine ground term.

For a phase function satisfying \(|F|\leq A g\), the kinetic
Gaussian-score estimate gives, for \(0\leq\gamma<\sigma\),
\[
 \sup_x\||D_v|^\gamma S_hF(x,\cdot)\|_2
                         \leq C_\gamma A h^{-\gamma/\sigma}\|g\|_2.
                                                                  \tag{FPR10}
\]
It includes the initial-\(v\) kinetic shear. To see its pointwise
\(x\) scope, write an integer derivative as the Gaussian
translation score in direction \((he_j,e_j)\), square by Jensen,
and integrate \(v\). For every noise realization
\(\int g(v+L_h)^2dv=Z\), even though the score and \(L_h\) may be
correlated. The score's squared expectation is \(C h^{-2k/\sigma}\);
interpolation gives FPR10. This is the exact FNT7--8 estimate.

Apply FPR10 to FPR6, using FPR9 and the integrability of
\(h^{-\gamma/\sigma}\). For every fixed
\(\sigma/2<\gamma<\sigma\),
\[
 \sup_{s,x}\||D_v|^\gamma G_{\rho,i}(s,x,\cdot)\|_2^2
                                      \leq C_{\Delta,\gamma}Z\rho^{-2\sigma}.
                                                                  \tag{FPR11}
\]
All constants are independent of individual classical derivative
norms and of the actual source parent law.

## 4. Frequency splitting isolates the sole unpaid energy

Define the normalized fine-remainder trace
\[
 {\mathfrak R}_\rho=
       Z^{-1}\int d{\cal S}\,
            \||D_v|^{\sigma/2}R_\rho(s,X_s,\cdot)\|_2^2.       \tag{FPR12}
\]
It is finite at each fixed classical stage. No uniform bound is
presumed.

For any \(N\geq1\), split velocity Fourier frequency into
\(|\xi|\leq N\) and \(|\xi|>N\). Using FPR7 only on the high
frequencies gives
\[
 \begin{split}
 \||D_v|^{\sigma/2}F_i\|_2^2
 &\leq N^\sigma\|F_i\|_2^2
       +2N^{\sigma-2\gamma}\||D_v|^\gamma G_{\rho,i}\|_2^2
       +2\||D_v|^{\sigma/2}R_{\rho,i}\|_2^2.                 \tag{FPR13}
 \end{split}
\]
The low frequencies use the actual small receiving error:
\[
 \|F_i(s,x,\cdot)\|_2^2
             \leq Z\int\eta(v)|U(s,x,v)-i|\,dv .
\]
Apply the complete constant-reference ground identity, bounding the
actual \(q\) above by \(\Lambda\) before symmetrizing. Its potential
\(L_0g/g\) is uniformly bounded. FPR11--13 therefore give
\[
 \boxed{\quad
 {\cal E}_{\rm src}
   \leq C_{\Delta,\gamma}\left[
       N^\sigma\delta
       +M N^{\sigma-2\gamma}\rho^{-2\sigma}
       +{\mathfrak R}_\rho+\delta\right].
 \quad}                                                       \tag{FPR14}
\]
This is an unconditional inequality at every unrestricted native
classical stage. Its fine term is left intact.

For \(M>0\), \(0<\epsilon=\delta/M\leq1\), take
\[
 \gamma=3\sigma/4,\qquad
 N=\epsilon^{-1/(2\sigma)},\qquad
 \rho=\epsilon^{1/(16\sigma)}.
\]
The first two powers in FPR14 are \(M\epsilon^{1/2}\) and
\(M\epsilon^{1/8}\). Hence
\[
 \boxed{\quad
 {\cal E}_{\rm src}
 \leq C_\Delta M\epsilon^{1/8}
       +C_\Delta{\mathfrak R}_{\,\epsilon^{1/(16\sigma)}} .
 \quad}                                                       \tag{FPR15}
\]
No field derivative or reference/actual path comparison is hidden
in the paid term. The fine ground-potential term was already
included in \(G_{\rho,i}\); it is not charged a second time.

If \(\delta=0\), the actual receiver field equals its bit for
\(\eta\,dv\)-almost every velocity at almost every source point.
Since \(\eta>0\), its complete jump energy is zero there.
Thus \({\cal E}_{\rm src}=0\) directly. FPR15 is needed only
for the quantitative small positive errors.

## 5. Precisely what the native work does not yet pay

A sufficient new estimate would be
\[
 {\mathfrak R}_{\,\epsilon^{1/(16\sigma)}}
       \leq M\omega(\epsilon),\qquad
 \omega(\epsilon)\longrightarrow0,                           \tag{FPR16}
\]
uniformly along the ORIGINAL native classical sequence, with its
same source and future reward. FPR16 is OPEN.

At a fixed classical index, original evenness and the individual
weighted second derivatives of \(gU\) give
\[
 |{\cal T}_{\rho,0}|\leq C_j\rho^{2-\sigma}g,\qquad
 {\mathfrak R}_\rho\leq C_j^2M\rho^{4-2\sigma}.                \tag{FPR17}
\]
The integrable \(h^{-1/2}\) reference half-energy score justifies
the second bound. The derivative constant \(C_j\) is not uniform.
Therefore the stagewise limit \(\rho\downarrow0\) in FPR17 does
not establish FPR16 at the cutoff chosen before the native limit.

There are two concrete failures of a tempting direct use of
ordinary/count-weighted work.

First, on a finite annulus \(\zeta<|w|<\rho\), Cauchy--Schwarz gives
only
\[
 \left|\frac{{\cal T}_{\zeta,\rho,0}}{g}\right|^2
   \leq C\zeta^{-\sigma}
                 \int_{\zeta<|w|<\rho}Q_g|\Delta_wU|^2\nu_\sigma(dw).
                                                                  \tag{FPR18}
\]
The coefficient diverges as \(\zeta\downarrow0\). The principal
operator costs more than the native first-difference quadratic
work. Its PV cancellation cannot be discarded inside an absolute
Cauchy--Schwarz estimate.

Second, even a bound on the fine forcing at actual occupied phase
points would not automatically bound FPR12. The \(S_h\) in FPR6
evaluates that ACTUAL forcing at the future points of a constant
REFERENCE process. The measure in FPR12 still starts at the same
actual source parent; replacing its subsequent reference path
occupation by the actual ordinary/count-weighted occupation would
be a separate unproved estimate. Neither BAT's true age-bracket
identity nor FNT/LOR makes that replacement.

One can see the coefficient obstruction explicitly in a velocity
duality formula. At finite annuli, writing
\[
 b_v=b(v,w),\quad b_w=b(v+w,-w),\quad
 \bar b=(b_v+b_w)/2,\quad
 \bar\phi=(\phi(v)+\phi(v+w))/2,
\]
receiver exchange gives
\[
 \int g(v)\phi(v){\cal T}_{\zeta,\rho,0}(v)\,dv
 =-\frac12\int g(v)g(v+w)\Delta U
       [\bar b\,\Delta\phi+\bar\phi\,(b_w-b_v)]\,dv\,\nu_\sigma(dw).
                                                                  \tag{FPR19}
\]
The first term has the usual difference-on-test structure.
The second contains the SAME physical mark's receiver coefficient
increment. Original evenness does not set \(b_w=b_v\).
With only bounded contrast it need not have any small-mark gain.
This is an exact row commutator, not a hypothetical new source.

Actual and reference path laws can even be mutually singular for
different leading stable activities, as the annular-count calculation
in FIM demonstrates. That does not itself disprove FPR16; it does
rule out an automatic bounded path-likelihood comparison as its proof.

## 6. Scope and continuation

FPR15 says that all coarse backward forcing can be paid by a positive
native error power after deterministic choices of velocity frequency
and mark cutoff. The sole unpaid trace is the common actual harmonic
fine operator in FPR12. Its bit dependence has canceled exactly.

Proving FPR16 would pay this receiving trace and therefore the GPE/GWT
REFERENCE cross-source estimates at every stable order. It would
not, by itself, establish the unrestricted actual full-backward-test
energy estimate or a favorable sign for HBT21's immutable source.
Those interfaces must still be retained if this route is continued.

The next executable mathematical action is to estimate the SAME
\({\mathfrak R}_\rho\) using an actual-law trace or a paid version
of FPR19's receiver coefficient commutator. A fresh prior, a cutoff
law's harmonic field, or a reference occupation cannot replace the
objects in FPR12.

## Exact source bindings

- NLA v2:
  research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- FNT26 v1:
  notes/native_finite_activity_harmonic_receiving_trace_and_actual_cross_leg.md,
  frozen 0c1c46dc1dd1b63c21fe780f75d33a5ee41aed2e.
  Its Gaussian score and ground-energy proofs were read completely.
  FPR10 and the full ground identity are reconstructed here at their
  exact fixed-classical-stage scope.
- LOR26 v1:
  notes/challenge_lower_order_residual_native_receiving_trace.md,
  4285c7695af42592a912deba344573690d0e7be7;
  root audit 34e74dcccc3b2c405f407d03061ff64c2e6e7f98.
- BAT26 v1:
  notes/challenge_exact_native_receiving_age_bracket_measure.md,
  8d6da52bcd740099d1f77f54789e406553136dbf.
- HBT26 v1:
  notes/challenge_harmonic_source_square_transfer_to_immutable_risk.md,
  a5ea5d5688beadd69fbd916179c24752334d5463.
- FIM26 v1:
  notes/challenge_future_increment_receiver_decoding_and_actual_endpoint_moments.md,
  7c351400ecccdc8cf876565912d9fb026254db9b;
  root audit 3677e1a4f5f9d73f24d4275f97599c2c503fcb0e.

No unrestricted receiving-energy theorem or target resolution is
claimed by this isolation.
