(("content-org/"
  . ((org-mode . ((eval . (progn
                           (when (fboundp 'org-hugo-auto-export-mode)
                             (org-hugo-auto-export-mode 1))
                           (let ((local-project-root (or (and (fboundp '+project-root)
                                                              (+project-root))
                                                         (and buffer-file-name
                                                              (locate-dominating-file buffer-file-name ".git")))))
                             (when (and local-project-root buffer-file-name)
                               (setq-local org-download-image-dir
                                           (expand-file-name (concat "static/"
                                                                       (file-relative-name buffer-file-name
                                                                                           local-project-root))
                                                             local-project-root))
                               (make-directory org-download-image-dir t))))))))))